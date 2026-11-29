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
