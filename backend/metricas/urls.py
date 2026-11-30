"""Rotas URL do módulo metricas."""
from django.urls import path

from . import api

urlpatterns = [
    path("", api.Metricas.as_view(), name="metricas"),
    path("carga/", api.Carga.as_view(), name="carga"),
    path("progresso/", api.Progresso.as_view(), name="progresso"),
    path("progresso.csv", api.ProgressoCsv.as_view(), name="progresso-csv"),
]
