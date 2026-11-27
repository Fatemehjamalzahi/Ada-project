from django.db import models


class Meeting(models.Model):

    STATUS_CHOICES = [
        ("scheduled", "برنامه‌ریزی شده"),
        ("in_progress", "در حال برگزاری"),
        ("completed", "برگزار شده"),
        ("cancelled", "لغو شده"),
    ]

    MEETING_TYPE_CHOICES = [
        ("internal", "داخلی"),
        ("client", "مشتری"),
        ("partner", "شریک"),
        ("interview", "مصاحبه"),
        ("other", "سایر"),
    ]

    company = models.ForeignKey(
        "companies.Company",
        on_delete=models.CASCADE,
        related_name="meetings",
    )

    title = models.CharField(
        max_length=255
    )

    description = models.TextField(
        blank=True
    )

    organizer = models.ForeignKey(
        "employees.Employee",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="organized_meetings",
    )

    project = models.ForeignKey(
        "projects.Project",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="meetings",
    )

    meeting_type = models.CharField(
        max_length=20,
        choices=MEETING_TYPE_CHOICES,
        default="internal",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="scheduled",
    )

    start_time = models.DateTimeField()

    end_time = models.DateTimeField()

    location = models.CharField(
        max_length=255,
        blank=True,
    )

    agenda = models.TextField(
        blank=True
    )

    notes = models.TextField(
        blank=True
    )

    created_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_meetings",
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["start_time"]

class MeetingParticipant(models.Model):

    RESPONSE_CHOICES = [
        ("pending", "در انتظار پاسخ"),
        ("accepted", "تأیید شده"),
        ("declined", "رد شده"),
        ("tentative", "احتمالاً شرکت می‌کند"),
    ]

    ATTENDANCE_CHOICES = [
        ("unknown", "نامشخص"),
        ("present", "حاضر"),
        ("absent", "غایب"),
    ]

    meeting = models.ForeignKey(
        Meeting,
        on_delete=models.CASCADE,
        related_name="participants",
    )

    employee = models.ForeignKey(
        "employees.Employee",
        on_delete=models.CASCADE,
        related_name="meeting_participations",
    )

    role = models.CharField(
        max_length=100,
        blank=True,
    )

    response_status = models.CharField(
        max_length=20,
        choices=RESPONSE_CHOICES,
        default="pending",
    )

    attendance_status = models.CharField(
        max_length=20,
        choices=ATTENDANCE_CHOICES,
        default="unknown",
    )

    joined_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    left_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.employee} - {self.meeting}"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["meeting", "employee"],
                name="unique_employee_per_meeting",
            )
        ]

class MeetingDecision(models.Model):

    STATUS_CHOICES = [
        ("pending", "در انتظار اجرا"),
        ("in_progress", "در حال اجرا"),
        ("completed", "انجام شده"),
        ("cancelled", "لغو شده"),
    ]

    meeting = models.ForeignKey(
        Meeting,
        on_delete=models.CASCADE,
        related_name="decisions",
    )

    decision = models.TextField()

    responsible = models.ForeignKey(
        "employees.Employee",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="meeting_decisions",
    )

    due_date = models.DateTimeField(
        null=True,
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )

    created_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_meeting_decisions",
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )
    task = models.OneToOneField(
        "tasks.Task",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="source_decision",
    )

    def __str__(self):
        return self.decision[:80]