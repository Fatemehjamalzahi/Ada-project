from django.db import transaction
from django.utils import timezone

from .models import Notification
from reminders.models import Reminder


@transaction.atomic
def create_notification_from_reminder(
    *,
    reminder,
):
    """
    Create an in-app notification from a pending reminder.
    """

    if reminder.status != "pending":
        return None

    notification = Notification.objects.create(
        company=reminder.company,
        user=reminder.user,
        title=reminder.title,
        message=reminder.message or reminder.title,
        notification_type="reminder",
        reminder=reminder,
    )

    reminder.status = "sent"
    reminder.sent_at = timezone.now()

    reminder.save(
        update_fields=[
            "status",
            "sent_at",
            "updated_at",
        ]
    )

    return notification


@transaction.atomic
def process_due_reminders(*, company=None):
    """
    Find due reminders and convert them into notifications.
    """

    now = timezone.now()

    reminders = Reminder.objects.filter(
        status="pending",
        remind_at__lte=now,
        channel="in_app",
    )

    if company is not None:
        reminders = reminders.filter(
            company=company
        )

    notifications = []

    for reminder in reminders:
        notification = create_notification_from_reminder(
            reminder=reminder
        )

        if notification is not None:
            notifications.append(notification)

    return notifications


@transaction.atomic
def mark_notification_as_read(
    *,
    notification,
):
    if notification.status == "read":
        return notification

    notification.status = "read"
    notification.read_at = timezone.now()

    notification.save(
        update_fields=[
            "status",
            "read_at",
            "updated_at",
        ]
    )

    return notification


def get_unread_notifications(
    *,
    user,
    company=None,
):
    queryset = Notification.objects.filter(
        user=user,
        status="unread",
    )

    if company is not None:
        queryset = queryset.filter(
            company=company
        )

    return queryset.order_by(
        "-created_at"
    )