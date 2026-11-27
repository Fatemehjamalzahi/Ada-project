from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from companies.models import Company
from employees.models import Employee
from projects.models import Project
from tasks.models import Task
from reminders.models import Reminder

from .models import Meeting, MeetingDecision
from .services import create_task_from_decision


class MeetingDecisionAutomationTests(TestCase):

    def setUp(self):

        self.company = Company.objects.create(
            name="شرکت تست",
            industry="technology",
        )

        self.user = User.objects.create_user(
            username="ceo",
            password="testpass123",
        )

        self.employee = Employee.objects.create(
            company=self.company,
            user=self.user,
            first_name="علی",
            last_name="محمدی",
            job_title="مدیر فنی",
        )

        self.project = Project.objects.create(
            company=self.company,
            name="پروژه تست",
            manager=self.employee,
        )

        self.meeting = Meeting.objects.create(
            company=self.company,
            title="جلسه بررسی سرور",
            organizer=self.employee,
            project=self.project,
            start_time=timezone.now()
            + timedelta(hours=2),
            end_time=timezone.now()
            + timedelta(hours=3),
            created_by=self.user,
        )

    def test_decision_creates_task(self):

        due_date = timezone.now() + timedelta(
            days=3
        )

        decision = MeetingDecision.objects.create(
            meeting=self.meeting,
            decision="علی مشکل سرور را برطرف کند.",
            responsible=self.employee,
            due_date=due_date,
            created_by=self.user,
        )

        task = create_task_from_decision(
            decision=decision,
            created_by=self.user,
        )

        self.assertIsNotNone(task)

        self.assertEqual(
            task.company,
            self.company,
        )

        self.assertEqual(
            task.project,
            self.project,
        )

        self.assertEqual(
            task.assigned_to,
            self.employee,
        )

        self.assertEqual(
            task.due_date,
            due_date,
        )

        decision.refresh_from_db()

        self.assertEqual(
            decision.task,
            task,
        )

        self.assertEqual(
            decision.status,
            "in_progress",
        )

    def test_decision_does_not_create_duplicate_task(self):

        decision = MeetingDecision.objects.create(
            meeting=self.meeting,
            decision="علی مشکل سرور را برطرف کند.",
            responsible=self.employee,
            due_date=timezone.now()
            + timedelta(days=3),
            created_by=self.user,
        )

        task1 = create_task_from_decision(
            decision=decision,
            created_by=self.user,
        )

        task2 = create_task_from_decision(
            decision=decision,
            created_by=self.user,
        )

        self.assertEqual(
            task1.id,
            task2.id,
        )

        self.assertEqual(
            Task.objects.count(),
            1,
        )

    def test_decision_creates_reminder(self):

        due_date = timezone.now() + timedelta(
            days=3
        )

        decision = MeetingDecision.objects.create(
            meeting=self.meeting,
            decision="علی مشکل سرور را برطرف کند.",
            responsible=self.employee,
            due_date=due_date,
            created_by=self.user,
        )

        task = create_task_from_decision(
            decision=decision,
            created_by=self.user,
        )

        reminder = Reminder.objects.filter(
            content_type__model="task",
            object_id=task.id,
        ).first()

        self.assertIsNotNone(
            reminder
        )

        self.assertEqual(
            reminder.user,
            self.user,
        )