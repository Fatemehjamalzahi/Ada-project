from django.db import models


class Company(models.Model):

    INDUSTRY_CHOICES = [
        ("technology", "فناوری اطلاعات"),
        ("finance", "مالی"),
        ("retail", "خرده فروشی"),
        ("manufacturing", "تولیدی"),
        ("services", "خدماتی"),
        ("other", "سایر"),
    ]

    name = models.CharField(
        max_length=255
    )

    industry = models.CharField(
        max_length=50,
        choices=INDUSTRY_CHOICES,
        blank=True
    )

    description = models.TextField(
        blank=True
    )

    employee_count = models.PositiveIntegerField(
        default=0
    )

    website = models.URLField(
        blank=True
    )

    phone = models.CharField(
        max_length=50,
        blank=True
    )

    email = models.EmailField(
        blank=True
    )

    address = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name


class CompanyMembership(models.Model):

    ROLE_CHOICES = [
        ("ceo", "مدیرعامل"),
        ("manager", "مدیر"),
        ("employee", "کارمند"),
        ("admin", "ادمین"),
    ]

    user = models.ForeignKey(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="company_memberships",
    )

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="memberships",
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="employee",
    )

    is_active = models.BooleanField(
        default=True
    )

    joined_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "company"],
                name="unique_user_company",
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.company}"