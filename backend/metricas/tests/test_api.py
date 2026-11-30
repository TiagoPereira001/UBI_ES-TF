"""Testes do módulo metricas."""
from django.test import TestCase

from backlog.tests.base import Dados


class ApiMetricas(Dados, TestCase):
    def test_qualquer_um_ve_e_o_periodo_vem_do_pedido(self):
        self.aprovado("Exportar")
        resposta = self.client.get("/api/metricas/?dias=30")
        self.assertEqual((resposta.status_code, resposta.data["dias"], resposta.data["aprovados"]), (200, 30, 1))

    def test_periodo_estranho_passa_a_90_dias(self):
        self.assertEqual(self.client.get("/api/metricas/?dias=abc").data["dias"], 90)
        self.assertEqual(self.client.get("/api/metricas/?dias=7").data["dias"], 90)
