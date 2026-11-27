from django.db import models


class Notification(models.Model):

    TYPE_CHOICES = [
        ("reminder", "یادآوری"),
        ("task", "وظیفه"),
        ("meeting", "جلسه"),
        ("project", "پروژه"),
        ("system", "سیستم"),
        ("alert", "هشدار"),
    ]

    STATUS_CHOICES = [
        ("unread", "خوانده نشده"),
        ("read", "خوانده شده"),
    ]

    company = models.ForeignKey(
        "companies.Company",
        on_delete=models.CASCADE,
        related_name="notifications",
    )

    user = models.ForeignKey(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="notifications",
    )

    title = models.CharField(
        max_length=255
    )

    message = models.TextField()

    notification_type = models.CharField(
        max_length=30,
        choices=TYPE_CHOICES,
        default="system",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="unread",
    )

    # Link back to the Reminder that generated this notification
    reminder = models.ForeignKey(
        "reminders.Reminder",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="notifications",
    )

    read_at = models.DateTimeField(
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
        ordering = ["-created_at"]