"""Erros apanhados na auditoria final: entradas estranhas não dão 500 e as listas não fazem consultas a mais."""

from django.test import TestCase

from backlog.tests.base import Dados
from pedidos import servicos


class Auditoria(Dados, TestCase):
    def test_equipa_que_nao_e_um_numero_da_400(self):
        sprint = self.sprint()
        for equipa in ("abc", "9" * 30, "²"):
            with self.subTest(equipa):
                resposta = self.client.get(f"/api/backlog/sprints/{sprint.id}/quadro/", {"equipa": equipa})
                self.assertEqual(resposta.status_code, 400)

    def test_ids_enormes_dao_400(self):
        self.client.force_login(self.ricardo)
        for caminho, corpo in (
            ("/api/priorizacao/ordem/", {"ids": [2**100], "razao": "x"}),
            ("/api/backlog/", {"pedido": 2**100}),
            ("/api/roadmap/dependencias/", {"pedido": 2**100, "depende_de": 1}),
        ):
            with self.subTest(caminho):
                self.assertEqual(self.client.post(caminho, corpo, "application/json").status_code, 400)

    def test_a_lista_de_pedidos_nao_faz_uma_consulta_por_voto(self):
        self.client.force_login(self.sofia)

        def consultas(n):
            for i in range(n):
                servicos.criar_pedido(autor=self.sofia, titulo=f"Pedido {i}", descricao="x", categoria=self.cat)
            from django.db import connection
            from django.test.utils import CaptureQueriesContext

            with CaptureQueriesContext(connection) as c:
                self.client.get("/api/pedidos/")
            return len(c)

        self.assertEqual(consultas(2), consultas(5))
