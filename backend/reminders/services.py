from django.db import transaction
from django.utils import timezone

from .models import Reminder


@transaction.atomic
def create_reminder(
    *,
    company,
    user,
    title,
    remind_at,
    message="",
    channel="in_app",
    content_object=None,
):
    if channel not in dict(Reminder.CHANNEL_CHOICES):
        raise ValueError(
            f"Invalid reminder channel: {channel}"
        )

    if remind_at <= timezone.now():
        raise ValueError(
            "Reminder time must be in the future."
        )

    reminder = Reminder.objects.create(
        company=company,
        user=user,
        title=title,
        message=message,
        remind_at=remind_at,
        channel=channel,
    )

    if content_object is not None:
        reminder.content_object = content_object
        reminder.save(
            update_fields=[
                "content_type",
                "object_id",
                "updated_at",
            ]
        )

    return reminder


@transaction.atomic
def complete_reminder(
    *,
    reminder,
):
    if reminder.status == "completed":
        return reminder

    reminder.status = "completed"
    reminder.completed_at = timezone.now()

    reminder.save(
        update_fields=[
            "status",
            "completed_at",
            "updated_at",
        ]
    )

    return reminder


@transaction.atomic
def cancel_reminder(
    *,
    reminder,
):
    if reminder.status == "cancelled":
        return reminder

    reminder.status = "cancelled"

    reminder.save(
        update_fields=[
            "status",
            "updated_at",
        ]
    )

    return reminder


def get_due_reminders(*, company=None):
    now = timezone.now()

    queryset = Reminder.objects.filter(
        status="pending",
        remind_at__lte=now,
    )

    if company is not None:
        queryset = queryset.filter(
            company=company
        )

    return queryset.order_by("remind_at")