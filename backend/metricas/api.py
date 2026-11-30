"""Endpoints HTTP do módulo metricas."""
import csv

from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.views import APIView

from . import servicos


class Metricas(APIView):
    """Os números do dashboard (ecrã 14) para os últimos 30, 90 ou 365 dias."""

    def get(self, request):
        try:
            dias = int(request.query_params.get("dias", 90))
        except ValueError:
            dias = 90
        if dias not in servicos.PERIODOS:
            dias = 90
        return Response(servicos.metricas(dias))


class Carga(APIView):
    """A carga das equipas no sprint (ecrã 15)."""

    def get(self, request):
        return Response(servicos.carga())


class Progresso(APIView):
    """O progresso de cada release (ecrã 14)."""

    def get(self, request):
        return Response(servicos.progresso_do_roadmap())


def celula(valor):
    """Um título que comece por = + - @ era lido como fórmula na folha de cálculo: a plica impede-o."""
    texto = str(valor)
    return f"'{texto}" if texto.lstrip()[:1] in ("=", "+", "-", "@") else texto


class ProgressoCsv(APIView):
    """O que fica para trás em cada release e quanto atrasa, para levar à direção (US-29)."""

    def get(self, request):
        resposta = HttpResponse(content_type="text/csv; charset=utf-8")
        resposta["Content-Disposition"] = 'attachment; filename="progresso-do-roadmap.csv"'
        resposta.write("\ufeff")  # para o Excel ler os acentos
        escritor = csv.writer(resposta, delimiter=";")
        escritor.writerow(
            ["Release", "Data prevista", "Feito (%)", "Dias de atraso", "Por acabar", "Estado", "Compromisso"]
        )
        for r in servicos.progresso_do_roadmap():
            for p in r["por_fazer"]:
                compromisso = "sim" if p["compromisso"] else "não"
                linha = [r["nome"], r["data_prevista"], r["progresso"], r["dias_de_atraso"],
                         p["titulo"], p["estado_nome"], compromisso]
                escritor.writerow([celula(c) for c in linha])
        return resposta
