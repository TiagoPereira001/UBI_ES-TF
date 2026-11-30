"""Configuração Django do módulo metricas."""
from django.apps import AppConfig


class MetricasConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "metricas"
    verbose_name = "Dashboards e métricas"
