from django.db import models
from django.conf import settings
from simple_history.models import HistoricalRecords

class Task(models.Model):
    class Status(models.TextChoices):
        NOWY = 'NOWY', 'Nowy'
        W_TOKU = 'W_TOKU', 'W toku'
        ROZWIAZANY = 'ROZWIAZANY', 'Rozwiązany'

    name = models.CharField(max_length=255, verbose_name="Nazwa", null=False, blank=False)
    description = models.TextField(verbose_name="Opis", blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NOWY, verbose_name="Status")
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True, verbose_name="Przypisany użytkownik"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    history = HistoricalRecords()

    def __str__(self):
        return f"{self.pk}: {self.name} ({self.status})"

