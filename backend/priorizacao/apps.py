"""Configuração Django do módulo priorizacao."""
from django.apps import AppConfig


class PriorizacaoConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "priorizacao"
    verbose_name = "Priorização"
