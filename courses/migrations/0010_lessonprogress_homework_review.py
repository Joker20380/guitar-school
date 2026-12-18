from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ("courses", "0009_alter_courserequest_verification_channel"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(model_name="lessonprogress", name="homework_due_at", field=models.DateTimeField(blank=True, null=True, verbose_name="Срок домашнего задания")),
        migrations.AddField(model_name="lessonprogress", name="homework_approved", field=models.BooleanField(default=False, verbose_name="Домашнее задание проверено")),
        migrations.AddField(model_name="lessonprogress", name="homework_approved_at", field=models.DateTimeField(blank=True, null=True, verbose_name="Проверено в")),
        migrations.AddField(model_name="lessonprogress", name="homework_approved_by", field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="approved_homework", to=settings.AUTH_USER_MODEL, verbose_name="Проверил")),
    ]
