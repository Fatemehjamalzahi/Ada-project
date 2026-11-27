from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    assigned_to_name = serializers.SerializerMethodField()
    project_name = serializers.SerializerMethodField()

    class Meta:
        model = Task

        fields = [
            "id",
            "company",
            "project",
            "project_name",
            "title",
            "description",
            "assigned_to",
            "assigned_to_name",
            "created_by",
            "status",
            "priority",
            "due_date",
            "completed_at",
            "estimated_hours",
            "actual_hours",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "completed_at",
            "created_at",
            "updated_at",
        ]

    def get_assigned_to_name(self, obj):
        if obj.assigned_to:
            return str(obj.assigned_to)

        return None

    def get_project_name(self, obj):
        if obj.project:
            return obj.project.name

        return None