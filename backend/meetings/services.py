from django.db import transaction

from tasks.models import Task
from reminders.services import create_reminder

from .models import MeetingDecision


@transaction.atomic
def create_task_from_decision(
    *,
    decision,
    created_by=None,
    reminder_before_hours=24,
):
    """
    Convert a meeting decision into an executable task.
    """

    # Prevent duplicate task creation
    if decision.task is not None:
        return decision.task

    meeting = decision.meeting

    task = Task.objects.create(
        company=meeting.company,
        project=meeting.project,
        title=decision.decision[:255],
        description=(
            f"این Task از تصمیم جلسه «{meeting.title}» "
            f"ایجاد شده است.\n\n"
            f"تصمیم:\n{decision.decision}"
        ),
        assigned_to=decision.responsible,
        created_by=created_by or decision.created_by,
        status="todo",
        priority="medium",
        due_date=decision.due_date,
    )

    decision.task = task
    decision.status = "in_progress"

    decision.save(
        update_fields=[
            "task",
            "status",
            "updated_at",
        ]
    )

    # Create reminder if decision has a deadline
    if decision.due_date is not None:

        from datetime import timedelta

        reminder_time = (
            decision.due_date
            - timedelta(hours=reminder_before_hours)
        )

        # Only create reminder if reminder time is still in the future
        from django.utils import timezone

        if reminder_time > timezone.now():

            # The reminder recipient should be the task creator
            # if available. Otherwise use the CEO/decision creator.
            reminder_user = (
                task.created_by
                or decision.created_by
            )

            if reminder_user is not None:
                create_reminder(
                    company=meeting.company,
                    user=reminder_user,
                    title=f"یادآوری Task: {task.title}",
                    message=(
                        f"مهلت انجام این Task نزدیک است.\n"
                        f"مسئول: {decision.responsible}"
                    ),
                    remind_at=reminder_time,
                    content_object=task,
                )

    return task