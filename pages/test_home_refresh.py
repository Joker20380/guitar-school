from datetime import timedelta

from django.test import TestCase
from django.test.html import parse_html
from django.utils import timezone

from journal.models import Article
from .templatetags.copy import emphasize_school
from .test_author_copy import select, visible_text


class HomeRefreshTests(TestCase):
    def test_direction_order_brand_emphasis_and_symbol_in_both_languages(self):
        for language in ("en", "ru"):
            with self.subTest(language=language):
                self.client.cookies["phoenix_songs_language"] = language
                response = self.client.get("/")
                home = parse_html(response.content.decode())
                cards = select(home, ".direction-card")
                self.assertEqual([dict(card.attributes)["id"] for card in cards], ["guitar", "russian"])
                emphasis = select(home, "#directions .section-heading strong")
                self.assertEqual([visible_text(element) for element in emphasis], ["Phoenix Song"])
                self.assertEqual(len(select(home, "#russian svg")), 1)
                self.assertNotContains(response, "Aa / Аа")

    def test_brand_filter_escapes_surrounding_text(self):
        self.assertEqual(emphasize_school('<script>Phoenix Song</script>'), '&lt;script&gt;<strong>Phoenix Song</strong>&lt;/script&gt;')

    def test_navigation_targets_exist_without_published_reviews(self):
        for language in ("en", "ru"):
            with self.subTest(language=language):
                self.client.cookies["phoenix_songs_language"] = language
                response = self.client.get("/")
                home = parse_html(response.content.decode())
                for anchor in ("directions", "reviews"):
                    self.assertEqual(len(select(home, f"#{anchor}")), 1)
                    for navigation in (".desktop-nav", ".mobile-nav"):
                        self.assertEqual(len(select(home, f"{navigation} a[href=/#{anchor}]")), 1)
                self.assertEqual(len(select(home, "h1")), 1)
                self.assertEqual(len(select(home, "#tuner .tuner-header h2")), 1)
                self.assertEqual(len(select(home, "#startButton")), 1)
                self.assertEqual(len(select(home, "#metronomeToggle")), 1)
                self.assertContains(response, "tuner/js/tuner.js", count=1)
                self.assertContains(response, "tuner/js/metronome.js", count=1)

    def test_standalone_tuner_reuses_localized_panel(self):
        for language, heading in (("en", "Guitar tuner"), ("ru", "Гитарный тюнер")):
            with self.subTest(language=language):
                self.client.cookies["phoenix_songs_language"] = language
                page = parse_html(self.client.get("/tuner/").content.decode())
                self.assertEqual(visible_text(select(page, "h1")[0]), heading)
                self.assertEqual(len(select(page, "#startButton")), 1)
                self.assertEqual(len(select(page, ".back-link")), 1)

    def test_latest_three_published_articles_localization_and_fallback(self):
        now = timezone.now()
        articles = []
        for position in range(4):
            articles.append(Article.objects.create(
                title=f"Article {position}", title_ru=f"Статья {position}",
                slug=f"article-{position}", content="Test content",
                excerpt=f"Excerpt {position}", excerpt_ru=f"Описание {position}",
                is_published=True, published_at=now - timedelta(days=position),
            ))
        Article.objects.create(title="Private draft", slug="private-draft", content="Private", is_published=False, published_at=now)
        articles[1].title_ru = ""
        articles[1].excerpt_ru = ""
        articles[1].save()
        for language, titles in (("en", ["Article 0", "Article 1", "Article 2"]), ("ru", ["Статья 0", "Article 1", "Статья 2"])):
            with self.subTest(language=language):
                self.client.cookies["phoenix_songs_language"] = language
                response = self.client.get("/")
                home = parse_html(response.content.decode())
                self.assertEqual(list(response.context["latest_articles"]), articles[:3])
                self.assertEqual([visible_text(element) for element in select(home, ".home-article h3")], titles)
                self.assertEqual([dict(element.attributes)["href"] for element in select(home, ".home-article h3 a")], [article.get_absolute_url() for article in articles[:3]])
                self.assertContains(response, "Excerpt 1")
                self.assertNotContains(response, "private-draft")

    def test_articles_without_publication_date_use_creation_date(self):
        old = Article.objects.create(title="Old", slug="old", content="Test", is_published=True, published_at=timezone.now() - timedelta(days=2))
        undated = Article.objects.create(title="Undated", slug="undated", content="Test", is_published=True)
        self.assertEqual(list(self.client.get("/").context["latest_articles"]), [undated, old])

    def test_empty_blog_keeps_button_and_no_fabricated_articles(self):
        self.client.cookies["phoenix_songs_language"] = "ru"
        response = self.client.get("/")
        home = parse_html(response.content.decode())
        self.assertFalse(select(home, ".home-article"))
        self.assertEqual(visible_text(select(home, ".blog-button")[0]), "Наш блог")
        self.assertContains(response, "Первые статьи скоро появятся")

    def test_blog_intro_is_translated_only_in_russian(self):
        self.assertContains(self.client.get("/journal/"), "Your guide to music from around the world.")
        self.client.cookies["phoenix_songs_language"] = "ru"
        response = self.client.get("/journal/")
        self.assertContains(response, "Твой путеводитель по музыке со всего мира.")
        self.assertContains(response, "находи полезные музыкальные советы и вдохновение!")
        self.assertNotContains(response, "Your guide to music")
