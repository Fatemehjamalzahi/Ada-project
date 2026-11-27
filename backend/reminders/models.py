from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType


class Reminder(models.Model):

    STATUS_CHOICES = [
        ("pending", "در انتظار"),
        ("sent", "ارسال شده"),
        ("completed", "انجام شده"),
        ("cancelled", "لغو شده"),
    ]

    CHANNEL_CHOICES = [
        ("in_app", "داخل برنامه"),
        ("email", "ایمیل"),
        ("sms", "پیامک"),
    ]

    company = models.ForeignKey(
        "companies.Company",
        on_delete=models.CASCADE,
        related_name="reminders",
    )

    user = models.ForeignKey(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="reminders",
    )

    title = models.CharField(
        max_length=255
    )

    message = models.TextField(
        blank=True
    )

    remind_at = models.DateTimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )

    channel = models.CharField(
        max_length=20,
        choices=CHANNEL_CHOICES,
        default="in_app",
    )

    # Generic relation to Task, Meeting, Decision, etc.
    content_type = models.ForeignKey(
        ContentType,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )

    object_id = models.PositiveBigIntegerField(
        null=True,
        blank=True,
    )

    content_object = GenericForeignKey(
        "content_type",
        "object_id",
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    sent_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["remind_at"]