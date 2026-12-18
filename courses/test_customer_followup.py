from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .homework import homework_status
from .models import Course, CourseEnrollment, Lesson, LessonProgress


class PublicCatalogTests(TestCase):
    def setUp(self):
        self.course = Course.objects.create(
            title="A lesson", slug="public-a", short_description="Visible summary",
            description="PRIVATE-COURSE-DESCRIPTION", is_advertised=True,
        )
        self.hidden = Course.objects.create(
            title="B hidden", slug="hidden-b", short_description="Hidden summary", is_advertised=False,
        )
        self.inactive = Course.objects.create(
            title="C inactive", slug="inactive-c", is_advertised=True, is_active=False,
        )
        self.lesson = Lesson.objects.create(
            course=self.course, title="PRIVATE-LESSON", homework="PRIVATE-HOMEWORK",
            online_meeting_url="https://example.com/private-room",
        )

    def test_only_advertised_active_courses_and_public_metadata(self):
        for route in ("/", "/courses/"):
            response = self.client.get(route)
            self.assertContains(response, "Visible summary")
            self.assertNotContains(response, "Hidden summary")
            self.assertNotContains(response, "C inactive")
            self.assertNotContains(response, "PRIVATE-LESSON")
        detail = self.client.get(self.course.get_absolute_url())
        for private in ("PRIVATE-LESSON", "PRIVATE-HOMEWORK", "private-room", "PRIVATE-COURSE-DESCRIPTION"):
            self.assertNotContains(detail, private)
        self.assertEqual(self.client.get(self.hidden.get_absolute_url()).status_code, 404)
        self.assertEqual(self.client.post(reverse("courses:apply", args=[self.hidden.slug])).status_code, 404)

    def test_no_course_and_multiple_course_sorting(self):
        self.course.is_advertised = False
        self.course.save(update_fields=["is_advertised"])
        self.assertContains(self.client.get("/courses/"), "Courses will appear here")
        self.course.is_advertised = True
        self.course.save(update_fields=["is_advertised"])
        second = Course.objects.create(title="Z lesson", slug="public-z", is_advertised=True)
        page = self.client.get("/courses/")
        self.assertEqual([card["course"] for card in page.context["course_cards"]], [self.course, second])

    def test_access_cards_require_current_enrollment_and_hide_private_course(self):
        student = get_user_model().objects.create_user("catalog-student")
        enrollment = CourseEnrollment.objects.create(course=self.course, user=student, student_name="Student")
        self.client.force_login(student)
        self.assertContains(self.client.get("/courses/"), "Open course")
        enrollment.access_expires_at = timezone.now() - timedelta(seconds=1)
        enrollment.save(update_fields=["access_expires_at"])
        self.assertNotContains(self.client.get("/courses/"), "Open course")
        enrollment.access_expires_at = None
        enrollment.save(update_fields=["access_expires_at"])
        self.assertEqual(self.client.get(self.hidden.get_absolute_url()).status_code, 404)
        CourseEnrollment.objects.create(course=self.hidden, user=student, student_name="Student")
        self.assertRedirects(self.client.get(self.hidden.get_absolute_url()), reverse("courses:student_course", args=[self.hidden.slug]), fetch_redirect_response=False)
        self.assertNotContains(self.client.get("/courses/"), "Hidden summary")


class HomeworkReviewTests(TestCase):
    def setUp(self):
        self.student = get_user_model().objects.create_user("homework-student")
        self.course = Course.objects.create(title="Study", slug="homework-study")
        self.lesson = Lesson.objects.create(course=self.course, title="Practice", homework="Play a chord")
        self.enrollment = CourseEnrollment.objects.create(course=self.course, user=self.student, student_name="Student")
        self.progress = LessonProgress.objects.create(enrollment=self.enrollment, lesson=self.lesson, is_completed=True)

    def test_status_boundaries_and_original_progress(self):
        now = timezone.now()
        self.assertEqual(homework_status(self.progress, now), "pending")
        self.progress.homework_due_at = now + timedelta(hours=24, seconds=1)
        self.assertEqual(homework_status(self.progress, now), "pending")
        self.progress.homework_due_at = now + timedelta(hours=24)
        self.assertEqual(homework_status(self.progress, now), "soon")
        self.progress.homework_due_at = now
        self.assertEqual(homework_status(self.progress, now), "overdue")
        self.progress.homework_approved = True
        self.assertEqual(homework_status(self.progress, now), "approved")
        self.progress.refresh_from_db()
        self.assertTrue(self.progress.is_completed)
        self.assertFalse(self.progress.homework_approved)

    def test_wrong_course_and_naive_deadline_fail_validation(self):
        other = Course.objects.create(title="Other", slug="other-study")
        wrong = Lesson.objects.create(course=other, title="Wrong")
        with self.assertRaises(ValidationError):
            LessonProgress(enrollment=self.enrollment, lesson=wrong).full_clean()
        with self.assertRaises(ValidationError):
            LessonProgress(enrollment=self.enrollment, lesson=self.lesson, homework_due_at=timezone.now().replace(tzinfo=None)).clean()

    def test_student_cannot_forge_review_or_change_expired_progress(self):
        self.client.force_login(self.student)
        url = reverse("courses:mark_lesson_complete", args=[self.course.slug, self.lesson.pk])
        self.client.post(url, {"complete": "0", "homework_approved": "on", "homework_approved_by": self.student.pk})
        self.progress.refresh_from_db()
        self.assertFalse(self.progress.homework_approved)
        self.enrollment.access_expires_at = timezone.now() - timedelta(seconds=1)
        self.enrollment.save(update_fields=["access_expires_at"])
        self.client.post(url, {"complete": "1", "homework_approved": "on"})
        self.progress.refresh_from_db()
        self.assertFalse(self.progress.is_completed)

    def test_admin_post_reviews_and_revokes_without_visitor_control(self):
        reviewer = get_user_model().objects.create_superuser("homework-admin", "admin@example.test", "Test-Change-1!")
        self.client.force_login(reviewer)
        url = reverse("admin:courses_lessonprogress_change", args=[self.progress.pk])
        form = {
            "enrollment": self.enrollment.pk, "lesson": self.lesson.pk,
            "is_completed": "on", "student_note": "", "homework_due_at": "2026-12-19 18:00:00",
            "homework_approved": "on", "homework_approved_by": self.student.pk,
            "homework_approved_at": "2020-01-01 00:00:00", "_save": "Save",
        }
        self.assertEqual(self.client.post(url, form).status_code, 302)
        self.progress.refresh_from_db()
        self.assertTrue(self.progress.homework_approved)
        self.assertEqual(self.progress.homework_approved_by, reviewer)
        self.assertIsNotNone(self.progress.homework_approved_at)
        self.assertTrue(self.progress.is_completed)
        form.pop("homework_approved")
        self.assertEqual(self.client.post(url, form).status_code, 302)
        self.progress.refresh_from_db()
        self.assertFalse(self.progress.homework_approved)
        self.assertIsNone(self.progress.homework_approved_at)
        self.assertIsNone(self.progress.homework_approved_by)

    def test_staff_without_permissions_cannot_review(self):
        staff = get_user_model().objects.create_user("no-review-permission", is_staff=True)
        self.client.force_login(staff)
        url = reverse("admin:courses_lessonprogress_change", args=[self.progress.pk])
        self.assertEqual(self.client.post(url, {"homework_approved": "on"}).status_code, 403)
        self.progress.refresh_from_db()
        self.assertFalse(self.progress.homework_approved)
