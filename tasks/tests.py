from rest_framework.test import APITestCase
from rest_framework import status

from accounts.models import User
from companies.models import Company
from employees.models import Employee
from tasks.models import Task


class TaskCompanyIsolationTests(APITestCase):

    def setUp(self):

        self.company_a = Company.objects.create(
            name="Company A",
            industry="technology",
        )

        self.company_b = Company.objects.create(
            name="Company B",
            industry="technology",
        )

        self.user_a = User.objects.create_user(
            username="user_a",
            password="testpass123",
        )

        self.user_b = User.objects.create_user(
            username="user_b",
            password="testpass123",
        )

        self.employee_a = Employee.objects.create(
            company=self.company_a,
            user=self.user_a,
            first_name="علی",
            last_name="احمدی",
            job_title="Developer",
        )

        self.employee_b = Employee.objects.create(
            company=self.company_b,
            user=self.user_b,
            first_name="رضا",
            last_name="محمدی",
            job_title="Developer",
        )

        self.task_a = Task.objects.create(
            company=self.company_a,
            title="Company A Task",
        )

        self.task_b = Task.objects.create(
            company=self.company_b,
            title="Company B Task",
        )

    def test_user_can_only_see_own_company_tasks(self):

        self.client.force_authenticate(
            user=self.user_a
        )

        response = self.client.get(
            "/api/tasks/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        returned_ids = [
            item["id"]
            for item in response.data
        ]

        self.assertIn(
            self.task_a.id,
            returned_ids,
        )

        self.assertNotIn(
            self.task_b.id,
            returned_ids,
        )

    def test_user_cannot_access_other_company_task(self):

        self.client.force_authenticate(
            user=self.user_a
        )

        response = self.client.get(
            f"/api/tasks/{self.task_b.id}/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    def test_unauthenticated_user_cannot_access_tasks(self):
        self.client.force_authenticate(
            user=None
        )

        response = self.client.get(
            "/api/tasks/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )