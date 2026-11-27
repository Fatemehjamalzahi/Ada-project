from django.contrib import admin

from .models import Department, Employee


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "company",
        "manager",
        "created_at",
    )

    list_filter = (
        "company",
    )

    search_fields = (
        "name",
    )


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        "first_name",
        "last_name",
        "job_title",
        "company",
        "department",
        "manager",
        "status",
    )

    list_filter = (
        "company",
        "department",
        "status",
    )

    search_fields = (
        "first_name",
        "last_name",
        "email",
        "job_title",
    )