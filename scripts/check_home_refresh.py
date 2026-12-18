import argparse
import json
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


parser = argparse.ArgumentParser()
parser.add_argument("--base-url", default="http://127.0.0.1:8011")
parser.add_argument("--output", type=Path, default=Path(".preview/home-refresh"))
parser.add_argument("--expected-articles", type=int)
options = parser.parse_args()
options.output.mkdir(parents=True, exist_ok=True)
results = []

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=os.environ.get("CHROMIUM_EXECUTABLE_PATH") or None, args=["--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"])
    for width in (320, 390, 768, 1024, 1280, 1440):
        for language in ("en", "ru"):
            context = browser.new_context(viewport={"width": width, "height": 1000}, reduced_motion="reduce")
            context.add_cookies([{"name": "phoenix_songs_language", "value": language, "url": options.base_url}])
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            response = page.goto(options.base_url + "/", wait_until="domcontentloaded")
            page.evaluate("document.fonts.ready")
            assert response.status == 200
            assert page.locator("html").get_attribute("lang") == language
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, language, "overflow")
            assert page.locator("h1").count() == 1
            assert page.locator(".direction-card").evaluate_all("cards => cards.map(card => card.id)") == ["guitar", "russian"]
            guitar = page.locator("#guitar").bounding_box()
            russian = page.locator("#russian").bounding_box()
            assert russian["y"] >= guitar["y"] + guitar["height"]
            assert page.locator("#directions strong").inner_text() == "Phoenix Song"
            assert page.locator("#russian svg").count() == 1
            if width == 1440:
                assert page.locator("#community .container").bounding_box()["width"] > 1000
            article_count = page.locator(".home-article").count()
            assert article_count <= 3
            if options.expected_articles is not None:
                assert article_count == options.expected_articles
            for link in page.locator(".home-article h3 a").all():
                assert context.request.get(options.base_url + link.get_attribute("href")).status == 200
            if width < 768 and article_count > 1:
                belt = page.locator(".home-articles")
                belt.focus()
                page.keyboard.press("ArrowRight")
                page.wait_for_timeout(200)
                assert belt.evaluate("element => element.scrollLeft > 0")
                belt.evaluate("element => element.scrollTo({left: 0, behavior: 'instant'})")
            for anchor in ("directions", "reviews"):
                if width <= 1280:
                    page.locator("[data-mobile-toggle]").click()
                    page.locator(f'#mobile-menu a[href="/#{anchor}"]').click()
                    expect(page.locator("#mobile-menu")).to_be_hidden()
                else:
                    page.locator(f'.desktop-nav a[href="/#{anchor}"]').click()
                assert page.url.endswith("#" + anchor)
                target = page.locator("#" + anchor).bounding_box()
                header = page.locator(".site-header").bounding_box()
                assert target["y"] >= header["height"] - 1, (width, language, anchor, target, header)
            assert not page.locator('#statusPill').evaluate("element => element.classList.contains('active')")
            for frequency in ("440", "432"):
                page.locator(f'[data-reference-pitch="{frequency}"]').click()
                assert frequency in page.locator("#referencePitchValue").inner_text()
            page.locator("#tempoInput").fill("120")
            page.locator("#tempoInput").press("Tab")
            page.locator("#tempoUp").click()
            assert page.locator("#tempoInput").input_value() == "121"
            page.locator("#tempoDown").click()
            page.locator("#metronomeToggle").click()
            expect(page.locator("#metronomeToggle")).to_have_text("Остановить метроном" if language == "ru" else "Stop metronome")
            page.locator("#metronomeToggle").click()
            page.locator("#startButton").click()
            expect(page.locator("#statusPill")).to_have_text("Микрофон включён" if language == "ru" else "Microphone on")
            page.locator("#stopButton").click()
            expect(page.locator("#stopButton")).to_be_disabled()
            if width in (390, 1440):
                for section in ("directions", "community", "tuner"):
                    page.locator("#" + section).screenshot(path=str(options.output / f"{section}-{language}-{width}.png"), style=".site-header { visibility: hidden; }")
            page.goto(options.base_url + "/journal/", wait_until="domcontentloaded")
            intro = page.locator(".journal-hero p").inner_text()
            assert intro.startswith("Твой путеводитель" if language == "ru" else "Your guide")
            if width <= 1280:
                page.locator("[data-mobile-toggle]").click()
                page.locator('#mobile-menu a[href="/#directions"]').click()
            else:
                page.locator('.desktop-nav a[href="/#directions"]').click()
            page.wait_for_url("**/#directions")
            expect(page.locator("#startButton")).to_be_visible()
            page.goto(options.base_url + "/tuner/", wait_until="domcontentloaded")
            page.evaluate("document.fonts.ready")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
            assert page.locator(".tuner-header h1").count() == 1
            assert not errors, errors
            results.append({"width": width, "language": language, "articles": article_count, "result": "PASS", "microphone": "synthetic Chromium device only"})
            context.close()
    browser.close()

(options.output / "checks.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
print(f"PASS: {len(results)} bilingual layout, anchor, blog and tuner checks; no real microphone or form submissions")
