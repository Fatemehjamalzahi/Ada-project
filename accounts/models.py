from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = [
        ("ceo", "مدیرعامل"),
        ("manager", "مدیر"),
        ("employee", "کارمند"),
        ("admin", "ادمین"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="employee",
    )

    phone = models.CharField(
        max_length=30,
        blank=True,
    )

    def __str__(self):
        return self.get_full_name() or self.username