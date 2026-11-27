from .models import (
    Task,
    TaskStatusHistory,
    TaskActivity,
)
from django.contrib import admin
@admin.register(TaskStatusHistory)
class TaskStatusHistoryAdmin(admin.ModelAdmin):

    list_display = (
        "task",
        "old_status",
        "new_status",
        "changed_by",
        "changed_at",
    )

    list_filter = (
        "old_status",
        "new_status",
        "changed_at",
    )

    search_fields = (
        "task__title",
        "note",
    )

@admin.register(TaskActivity)
class TaskActivityAdmin(admin.ModelAdmin):

    list_display = (
        "task",
        "user",
        "action",
        "field_name",
        "created_at",
    )

    list_filter = (
        "action",
        "created_at",
    )

    search_fields = (
        "task__title",
        "description",
        "old_value",
        "new_value",
    )

    readonly_fields = (
        "created_at",
    )