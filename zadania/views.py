from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django_filters.rest_framework import DjangoFilterBackend
from .models import Task
from .serializers import TaskSerializer, TaskHistorySerializer
from .filters import TaskFilter

User = get_user_model()

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    queryset = Task.objects.all().order_by('-created_at')

    filter_backends = [DjangoFilterBackend]
    filterset_class = TaskFilter
    search_fields = ['name', 'description']

    @action(detail=True, methods=['get'], url_path='history')
    def history(self, request, pk=None):
        task = self.get_object()
        history = task.history.all().select_related('history_user').order_by('-history_date')
        serializer = TaskHistorySerializer(history, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='history_all')
    def history_all(self, request):
        history = Task.history.all().select_related('history_user').order_by('-history_date')
        serializer = TaskHistorySerializer(history, many=True)
        return Response(serializer.data)


"""
    Endpoints:
    - GET /zadanie/tasks/ - lista + filtrowanie
    - POST /zadanie/tasks/ - dodawanie
    - GET /zadanie/tasks/{id}/ - szczegóły
    - PATCH /zadanie/tasks/{id}/ - edycja
    - DELETE /zadanie/tasks/{id}/ - usuwanie
    - GET /zadanie/tasks/{id}/history/ - historia pojedynczego zadania
    - GET /zadanie/tasks/history_all/ - historia wszystkich zadań
    """