from django.test import TestCase

from accounts.models import User
from companies.models import Company
from employees.models import Employee
from tasks.models import Task

from .models import Project
from .services import (
    get_project_statistics,
    get_project_health,
)


class ProjectIntelligenceTests(TestCase):

    def setUp(self):

        self.company = Company.objects.create(
            name="شرکت تست",
            industry="technology",
        )

        self.user = User.objects.create_user(
            username="manager",
            password="testpass123",
        )

        self.employee = Employee.objects.create(
            company=self.company,
            user=self.user,
            first_name="علی",
            last_name="محمدی",
            job_title="مدیر پروژه",
        )

        self.project = Project.objects.create(
            company=self.company,
            name="پروژه تست",
            manager=self.employee,
        )

    def test_project_statistics(self):

        Task.objects.create(
            company=self.company,
            project=self.project,
            title="Task 1",
            status="completed",
        )

        Task.objects.create(
            company=self.company,
            project=self.project,
            title="Task 2",
            status="in_progress",
        )

        Task.objects.create(
            company=self.company,
            project=self.project,
            title="Task 3",
            status="todo",
        )

        statistics = get_project_statistics(
            self.project
        )

        self.assertEqual(
            statistics["total_tasks"],
            3,
        )

        self.assertEqual(
            statistics["completed_tasks"],
            1,
        )

        self.assertEqual(
            statistics["in_progress_tasks"],
            1,
        )

        self.assertEqual(
            statistics["todo_tasks"],
            1,
        )

        self.assertEqual(
            statistics["progress"],
            33.33,
        )

    def test_project_health(self):

        Task.objects.create(
            company=self.company,
            project=self.project,
            title="Task 1",
            status="completed",
        )

        Task.objects.create(
            company=self.company,
            project=self.project,
            title="Task 2",
            status="in_progress",
        )

        health = get_project_health(
            self.project
        )

        self.assertEqual(
            health["total_tasks"],
            2,
        )

        self.assertEqual(
            health["progress"],
            50.0,
        )

        self.assertEqual(
            health["risk_level"],
            "low",
        )