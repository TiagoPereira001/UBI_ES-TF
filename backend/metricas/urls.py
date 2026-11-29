from django.urls import path

from . import api

urlpatterns = [
    path("", api.Metricas.as_view(), name="metricas"),
]
