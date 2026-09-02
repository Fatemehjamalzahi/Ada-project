from django.db import transaction
from django.utils import timezone

from .models import (
    Task,
    TaskStatusHistory,
    TaskActivity,
)
@transaction.atomic
def change_task_status(
    *,
    task,
    new_status,
    user=None,
    note="",
):
    if new_status not in dict(Task.STATUS_CHOICES):
        raise ValueError(
            f"Invalid task status: {new_status}"
        )

    old_status = task.status

    if old_status == new_status:
        return task

    task.status = new_status

    if new_status == "completed":
        task.completed_at = timezone.now()
    else:
        task.completed_at = None

    task.save(
        update_fields=[
            "status",
            "completed_at",
            "updated_at",
        ]
    )

    TaskStatusHistory.objects.create(
        task=task,
        old_status=old_status,
        new_status=new_status,
        changed_by=user,
        note=note,
    )

    create_task_activity(
        task=task,
        action="status_changed",
        user=user,
        field_name="status",
        old_value=old_status,
        new_value=new_status,
        description=note,
    )

    return task
def create_task_activity(
    *,
    task,
    action,
    user=None,
    field_name="",
    old_value=None,
    new_value=None,
    description="",
):
    return TaskActivity.objects.create(
        task=task,
        user=user,
        action=action,
        field_name=field_name,
        old_value=str(old_value) if old_value is not None else None,
        new_value=str(new_value) if new_value is not None else None,
        description=description,
    )

@transaction.atomic
def change_task_priority(
    *,
    task,
    new_priority,
    user=None,
):
    if new_priority not in dict(Task.PRIORITY_CHOICES):
        raise ValueError(
            f"Invalid task priority: {new_priority}"
        )

    old_priority = task.priority

    if old_priority == new_priority:
        return task

    task.priority = new_priority

    task.save(
        update_fields=[
            "priority",
            "updated_at",
        ]
    )

    create_task_activity(
        task=task,
        action="priority_changed",
        user=user,
        field_name="priority",
        old_value=old_priority,
        new_value=new_priority,
        description=(
            f"اولویت از {old_priority} "
            f"به {new_priority} تغییر کرد."
        ),
    )

    return task

@transaction.atomic
def assign_task(
    *,
    task,
    employee,
    user=None,
):
    old_employee = task.assigned_to

    if old_employee == employee:
        return task

    task.assigned_to = employee

    task.save(
        update_fields=[
            "assigned_to",
            "updated_at",
        ]
    )

    old_name = (
        str(old_employee)
        if old_employee
        else None
    )

    new_name = (
        str(employee)
        if employee
        else None
    )

    create_task_activity(
        task=task,
        action="assigned",
        user=user,
        field_name="assigned_to",
        old_value=old_name,
        new_value=new_name,
        description=(
            f"مسئول Task به {new_name} تغییر کرد."
        ),
    )

    return task

@transaction.atomic
def change_task_deadline(
    *,
    task,
    new_deadline,
    user=None,
):
    old_deadline = task.due_date

    if old_deadline == new_deadline:
        return task

    task.due_date = new_deadline

    task.save(
        update_fields=[
            "due_date",
            "updated_at",
        ]
    )

    create_task_activity(
        task=task,
        action="deadline_changed",
        user=user,
        field_name="due_date",
        old_value=old_deadline,
        new_value=new_deadline,
        description="ددلاین Task تغییر کرد.",
    )

    return task

