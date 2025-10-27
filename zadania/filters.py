import django_filters
from django.contrib.auth import get_user_model
from .models import Task

User = get_user_model()

class TaskFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(field_name='name', lookup_expr='icontains')
    description = django_filters.CharFilter(field_name='description', lookup_expr='icontains')
    status = django_filters.ChoiceFilter(field_name='status', choices=Task.Status.choices)
    assigned_to = django_filters.ModelChoiceFilter(queryset=User.objects.all())
    id = django_filters.NumberFilter(field_name='id')

    class Meta:
        model = Task
        fields = ['id', 'name', 'description', 'status', 'assigned_to']

"""
    Filtrowanie zadań po każdym polu:
    - id
    - name (contains, case-insensitive)
    - description (contains, case-insensitive)
    - status (dokładnie)
    - assigned_to (ID użytkownika)
    """