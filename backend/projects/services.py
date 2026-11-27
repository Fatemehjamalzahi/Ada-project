from django.utils import timezone

from tasks.models import Task


def get_project_statistics(project):
    tasks = Task.objects.filter(
        project=project
    )

    total = tasks.count()

    completed = tasks.filter(
        status="completed"
    ).count()

    in_progress = tasks.filter(
        status="in_progress"
    ).count()

    todo = tasks.filter(
        status="todo"
    ).count()

    cancelled = tasks.filter(
        status="cancelled"
    ).count()

    overdue = tasks.filter(
        due_date__lt=timezone.now()
    ).exclude(
        status__in=["completed", "cancelled"]
    ).count()

    progress = 0

    if total > 0:
        progress = round(
            (completed / total) * 100,
            2,
        )

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "in_progress_tasks": in_progress,
        "todo_tasks": todo,
        "cancelled_tasks": cancelled,
        "overdue_tasks": overdue,
        "progress": progress,
    }
def get_blocked_tasks(project):
    tasks = Task.objects.filter(
        project=project
    ).prefetch_related(
        "dependencies"
    )

    blocked_tasks = []

    for task in tasks:

        if task.status in [
            "completed",
            "cancelled",
        ]:
            continue

        dependencies = task.dependencies.all()

        has_unfinished_dependency = dependencies.filter(
            status__in=[
                "todo",
                "in_progress",
            ]
        ).exists()

        if has_unfinished_dependency:
            blocked_tasks.append(task)

    return blocked_tasks

def get_project_health(project):
    statistics = get_project_statistics(project)

    blocked_tasks = get_blocked_tasks(project)

    overdue_count = statistics["overdue_tasks"]

    risk_level = "low"

    if overdue_count >= 5:
        risk_level = "critical"

    elif overdue_count >= 3:
        risk_level = "high"

    elif overdue_count >= 1:
        risk_level = "medium"

    if len(blocked_tasks) >= 3:
        if risk_level == "low":
            risk_level = "medium"

        elif risk_level == "medium":
            risk_level = "high"

    return {
        **statistics,
        "blocked_tasks_count": len(blocked_tasks),
        "risk_level": risk_level,
    }