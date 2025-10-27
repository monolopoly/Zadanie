from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Task

User = get_user_model()

class TaskSerializer(serializers.ModelSerializer):
    assigned_to = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = Task
        fields = ['id', 'name', 'status', 'assigned_to', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class TaskHistorySerializer(serializers.Serializer):
    id = serializers.IntegerField(source='pk', read_only=True)
    history_id = serializers.IntegerField(read_only=True)
    history_date = serializers.DateTimeField(read_only=True)
    history_type = serializers.CharField(read_only=True)
    name = serializers.CharField()
    status = serializers.CharField()
    assigned_to = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), allow_null=True)
    description = serializers.CharField(allow_blank=True, allow_null=True)
