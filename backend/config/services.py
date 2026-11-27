from django.utils import timezone

from tasks.models import Task
from projects.services import get_project_health
from meetings.models import Meeting, MeetingDecision
from reminders.models import Reminder


def get_executive_overview(*, company):
    """
    Generate a high-level snapshot of the company
    for the CEO dashboard.
    """

    now = timezone.now()

    # -------------------------
    # Tasks
    # -------------------------

    tasks = Task.objects.filter(
        company=company
    )

    total_tasks = tasks.count()

    completed_tasks = tasks.filter(
        status="completed"
    ).count()

    active_tasks = tasks.filter(
        status__in=[
            "todo",
            "in_progress",
        ]
    ).count()

    overdue_tasks = tasks.filter(
        due_date__lt=now
    ).exclude(
        status__in=[
            "completed",
            "cancelled",
        ]
    ).count()

    # -------------------------
    # Meetings
    # -------------------------

    meetings = Meeting.objects.filter(
        company=company
    )

    upcoming_meetings = meetings.filter(
        start_time__gte=now,
        status="scheduled",
    ).order_by(
        "start_time"
    )

    # -------------------------
    # Decisions
    # -------------------------

    decisions = MeetingDecision.objects.filter(
        meeting__company=company
    )

    pending_decisions = decisions.filter(
        status__in=[
            "pending",
            "in_progress",
        ]
    ).count()

    # -------------------------
    # Reminders
    # -------------------------

    pending_reminders = Reminder.objects.filter(
        company=company,
        status="pending",
    ).count()

    due_reminders = Reminder.objects.filter(
        company=company,
        status="pending",
        remind_at__lte=now,
    ).count()

    # -------------------------
    # Projects
    # -------------------------

    projects = company.projects.all()

    projects_at_risk = []

    for project in projects:

        health = get_project_health(
            project
        )

        if health["risk_level"] in [
            "high",
            "critical",
        ]:
            projects_at_risk.append({
                "project": project,
                "risk_level": health["risk_level"],
                "progress": health["progress"],
                "overdue_tasks": health["overdue_tasks"],
                "blocked_tasks": health[
                    "blocked_tasks_count"
                ],
            })

    # -------------------------
    # CEO Attention
    # -------------------------

    attention_items = []

    if overdue_tasks > 0:

        attention_items.append({
            "type": "overdue_tasks",
            "priority": "high",
            "title": "وظایف عقب‌افتاده",
            "message": (
                f"{overdue_tasks} وظیفه "
                "از موعد خود عبور کرده است."
            ),
        })

    if due_reminders > 0:

        attention_items.append({
            "type": "due_reminders",
            "priority": "high",
            "title": "یادآوری‌های سررسید شده",
            "message": (
                f"{due_reminders} یادآوری "
                "نیاز به بررسی دارد."
            ),
        })

    if pending_decisions > 0:

        attention_items.append({
            "type": "pending_decisions",
            "priority": "medium",
            "title": "تصمیمات در انتظار اجرا",
            "message": (
                f"{pending_decisions} تصمیم جلسه "
                "هنوز در حال پیگیری است."
            ),
        })

    if projects_at_risk:

        attention_items.append({
            "type": "projects_at_risk",
            "priority": "critical",
            "title": "پروژه‌های پرریسک",
            "message": (
                f"{len(projects_at_risk)} پروژه "
                "نیاز به توجه دارند."
            ),
        })

    return {
        "generated_at": now,

        "tasks": {
            "total": total_tasks,
            "completed": completed_tasks,
            "active": active_tasks,
            "overdue": overdue_tasks,
        },

        "meetings": {
            "upcoming_count": upcoming_meetings.count(),
            "next_meeting": (
                upcoming_meetings.first()
                if upcoming_meetings.exists()
                else None
            ),
        },

        "decisions": {
            "pending": pending_decisions,
        },

        "reminders": {
            "pending": pending_reminders,
            "due": due_reminders,
        },

        "projects": {
            "at_risk": projects_at_risk,
        },

        "attention_items": attention_items,
    }