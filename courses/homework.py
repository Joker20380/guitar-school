from datetime import timedelta
from django.utils import timezone


def homework_status(progress, now):
    if progress.homework_approved:
        return "approved"
    if progress.homework_due_at is None:
        return "pending"
    if progress.homework_due_at <= now:
        return "overdue"
    if progress.homework_due_at <= now + timedelta(hours=24):
        return "soon"
    return "pending"


def record_homework_review(progress, reviewer):
    if progress.homework_approved:
        progress.homework_approved_at = timezone.now()
        progress.homework_approved_by = reviewer
    else:
        progress.homework_approved_at = None
        progress.homework_approved_by = None
