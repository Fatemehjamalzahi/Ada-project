from django.db import models


class Project(models.Model):

    STATUS_CHOICES = [
        ("planning", "در حال برنامه‌ریزی"),
        ("active", "فعال"),
        ("completed", "تکمیل شده"),
        ("paused", "متوقف"),
        ("cancelled", "لغو شده"),
    ]

    PRIORITY_CHOICES = [
        ("low", "کم"),
        ("medium", "متوسط"),
        ("high", "زیاد"),
        ("critical", "بحرانی"),
    ]

    company = models.ForeignKey(
        "companies.Company",
        on_delete=models.CASCADE,
        related_name="projects",
    )

    name = models.CharField(
        max_length=255
    )

    description = models.TextField(
        blank=True
    )

    manager = models.ForeignKey(
        "employees.Employee",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="managed_projects",
    )

    team_members = models.ManyToManyField(
        "employees.Employee",
        blank=True,
        related_name="projects",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="planning",
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default="medium",
    )

    start_date = models.DateField(
        null=True,
        blank=True,
    )

    deadline = models.DateField(
        null=True,
        blank=True,
    )

    budget = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )
    RISK_CHOICES = [
        ("low", "ریسک پایین"),
        ("medium", "ریسک متوسط"),
        ("high", "ریسک بالا"),
        ("critical", "ریسک بحرانی"),
    ]
    risk_level = models.CharField(
        max_length=20,
        choices=RISK_CHOICES,
        default="low",
    )

    def __str__(self):
        return self.name