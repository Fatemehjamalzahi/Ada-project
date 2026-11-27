from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from companies.models import Company
from tasks.models import Task

from .models import Reminder
from .services import (
    create_reminder,
    complete_reminder,
    cancel_reminder,
    get_due_reminders,
)


class ReminderTests(TestCase):

    def setUp(self):
        self.company = Company.objects.create(
            name="شرکت تست",
            industry="technology",
        )

        self.user = User.objects.create_user(
            username="ceo",
            password="testpass123",
        )

    def test_create_reminder(self):

        remind_at = timezone.now() + timedelta(
            hours=2
        )

        reminder = create_reminder(
            company=self.company,
            user=self.user,
            title="جلسه مدیر فنی",
            message="بررسی تأخیر پروژه",
            remind_at=remind_at,
        )

        self.assertEqual(
            reminder.title,
            "جلسه مدیر فنی",
        )

        self.assertEqual(
            reminder.status,
            "pending",
        )

        self.assertEqual(
            reminder.user,
            self.user,
        )

    def test_reminder_can_be_linked_to_task(self):

        task = Task.objects.create(
            company=self.company,
            title="بررسی سرور",
        )

        remind_at = timezone.now() + timedelta(
            hours=2
        )

        reminder = create_reminder(
            company=self.company,
            user=self.user,
            title="پیگیری سرور",
            remind_at=remind_at,
            content_object=task,
        )

        self.assertEqual(
            reminder.content_object,
            task,
        )

    def test_complete_reminder(self):

        reminder = Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="Reminder Test",
            remind_at=timezone.now() + timedelta(
                hours=1
            ),
        )

        complete_reminder(
            reminder=reminder
        )

        reminder.refresh_from_db()

        self.assertEqual(
            reminder.status,
            "completed",
        )

        self.assertIsNotNone(
            reminder.completed_at
        )

    def test_cancel_reminder(self):

        reminder = Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="Reminder Test",
            remind_at=timezone.now() + timedelta(
                hours=1
            ),
        )

        cancel_reminder(
            reminder=reminder
        )

        reminder.refresh_from_db()

        self.assertEqual(
            reminder.status,
            "cancelled",
        )

    def test_get_due_reminders(self):

        Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="Due Reminder",
            remind_at=timezone.now() - timedelta(
                minutes=10
            ),
        )

        Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="Future Reminder",
            remind_at=timezone.now() + timedelta(
                hours=2
            ),
        )

        due_reminders = get_due_reminders(
            company=self.company
        )

        self.assertEqual(
            due_reminders.count(),
            1,
        )

        self.assertEqual(
            due_reminders.first().title,
            "Due Reminder",
        )