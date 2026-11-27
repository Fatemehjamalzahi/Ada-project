from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from companies.models import Company
from employees.models import Employee
from projects.models import Project
from tasks.models import Task
from meetings.models import Meeting, MeetingDecision
from reminders.models import Reminder

from .services import get_executive_overview


class ExecutiveIntelligenceTests(TestCase):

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

    def test_executive_overview(self):

        now = timezone.now()

        # Completed task
        Task.objects.create(
            company=self.company,
            project=self.project,
            title="Task completed",
            status="completed",
        )

        # Active task
        Task.objects.create(
            company=self.company,
            project=self.project,
            title="Task active",
            status="in_progress",
        )

        # Overdue task
        Task.objects.create(
            company=self.company,
            project=self.project,
            title="Task overdue",
            status="todo",
            due_date=now - timedelta(
                days=2
            ),
        )

        # Upcoming meeting
        Meeting.objects.create(
            company=self.company,
            title="جلسه مدیر فنی",
            organizer=self.employee,
            start_time=now + timedelta(
                hours=2
            ),
            end_time=now + timedelta(
                hours=3
            ),
            status="scheduled",
            created_by=self.user,
        )

        # Pending decision
        Meeting.objects.create(
            company=self.company,
            title="جلسه تصمیم‌گیری",
            organizer=self.employee,
            start_time=now + timedelta(
                days=1
            ),
            end_time=now + timedelta(
                days=1,
                hours=1,
            ),
            created_by=self.user,
        )

        meeting = Meeting.objects.last()

        MeetingDecision.objects.create(
            meeting=meeting,
            decision="بررسی وضعیت پروژه",
            responsible=self.employee,
            status="pending",
            created_by=self.user,
        )

        # Due reminder
        Reminder.objects.create(
            company=self.company,
            user=self.user,
            title="Reminder",
            remind_at=now - timedelta(
                minutes=10
            ),
            status="pending",
        )

        overview = get_executive_overview(
            company=self.company
        )

        self.assertEqual(
            overview["tasks"]["total"],
            3,
        )

        self.assertEqual(
            overview["tasks"]["completed"],
            1,
        )

        self.assertEqual(
            overview["tasks"]["active"],
            2,
        )

        self.assertEqual(
            overview["tasks"]["overdue"],
            1,
        )

        self.assertEqual(
            overview["meetings"]["upcoming_count"],
            2,
        )

        self.assertEqual(
            overview["decisions"]["pending"],
            1,
        )

        self.assertEqual(
            overview["reminders"]["due"],
            1,
        )

        self.assertTrue(
            len(overview["attention_items"]) >= 3
        )