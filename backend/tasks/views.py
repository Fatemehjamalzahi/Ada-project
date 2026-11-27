from rest_framework import viewsets

from common.permissions import (
    IsCompanyMember,
    IsSameCompany,
)

from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):

    serializer_class = TaskSerializer

    permission_classes = [
        IsCompanyMember,
        IsSameCompany,
    ]

    def get_queryset(self):

        user = self.request.user

        company = (
            user
            .employee_profile
            .company
        )

        return Task.objects.filter(
            company=company
        ).select_related(
            "project",
            "assigned_to",
            "created_by",
        )