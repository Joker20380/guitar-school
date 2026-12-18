from .access import evaluate_course_enrollment
from .models import Course, CourseEnrollment


def public_course_cards(user, limit=None):
    courses = Course.objects.filter(is_active=True, is_advertised=True).order_by("sort_order", "title", "pk")
    published = list(courses[:limit] if limit is not None else courses)
    enrollments = {}
    if user.is_authenticated and published:
        enrollments = {
            enrollment.course_id: enrollment
            for enrollment in CourseEnrollment.objects.filter(user=user, course_id__in=[course.pk for course in published])
        }
    return [
        {"course": course, "accessible": evaluate_course_enrollment(enrollments.get(course.pk)).allowed}
        for course in published
    ]
