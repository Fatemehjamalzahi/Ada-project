from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from companies.models import Company
from reminders.models import Reminder

from .models import Notification
from .services import (
    create_notification_from_reminder,
    process_due_reminders,
    mark_notification_as_read,
    get_unread_notifications,
)


class NotificationTests(TestCase):

    def setUp(self):
        self.company = Company.objects.create(
            name="شرکت تست",
            industry="technology",
        )

        self.user = User.objects.create_user(
            username="ceo",
            password="testpass123",
        )

    def test_create_notification_from_reminder(self):

        reminder = Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="جلسه مدیر فنی",
            message="جلسه تا ۳۰ دقیقه دیگر شروع می‌شود.",
            remind_at=timezone.now() - timedelta(
                minutes=5
            ),
        )

        notification = create_notification_from_reminder(
            reminder=reminder
        )

        self.assertIsNotNone(notification)

        self.assertEqual(
            notification.title,
            "جلسه مدیر فنی",
        )

        self.assertEqual(
            notification.user,
            self.user,
        )

        self.assertEqual(
            notification.status,
            "unread",
        )

        reminder.refresh_from_db()

        self.assertEqual(
            reminder.status,
            "sent",
        )

        self.assertIsNotNone(
            reminder.sent_at
        )

    def test_process_due_reminders(self):

        Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="Reminder 1",
            remind_at=timezone.now() - timedelta(
                minutes=10
            ),
        )

        Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="Reminder 2",
            remind_at=timezone.now() - timedelta(
                minutes=5
            ),
        )

        notifications = process_due_reminders(
            company=self.company
        )

        self.assertEqual(
            len(notifications),
            2,
        )

        self.assertEqual(
            Notification.objects.count(),
            2,
        )

    def test_due_reminder_is_not_processed_twice(self):

        reminder = Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="Important Reminder",
            remind_at=timezone.now() - timedelta(
                minutes=5
            ),
        )

        first_run = process_due_reminders(
            company=self.company
        )

        second_run = process_due_reminders(
            company=self.company
        )

        self.assertEqual(
            len(first_run),
            1,
        )

        self.assertEqual(
            len(second_run),
            0,
        )

        self.assertEqual(
            Notification.objects.count(),
            1,
        )

    def test_mark_notification_as_read(self):

        notification = Notification.objects.create(
            company=self.company,
            user=self.user,
            title="Test",
            message="Test message",
        )

        mark_notification_as_read(
            notification=notification
        )

        notification.refresh_from_db()

        self.assertEqual(
            notification.status,
            "read",
        )

        self.assertIsNotNone(
            notification.read_at
        )

    def test_get_unread_notifications(self):

        Notification.objects.create(
            company=self.company,
            user=self.user,
            title="Unread",
            message="Unread notification",
        )

        read_notification = Notification.objects.create(
            company=self.company,
            user=self.user,
            title="Read",
            message="Read notification",
            status="read",
            read_at=timezone.now(),
        )

        notifications = get_unread_notifications(
            user=self.user,
            company=self.company,
        )

        self.assertEqual(
            notifications.count(),
            1,
        )

        self.assertEqual(
            notifications.first().title,
            "Unread",
        )