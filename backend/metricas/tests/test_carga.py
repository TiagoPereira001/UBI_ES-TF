"""Testes do módulo metricas."""
from datetime import date

from django.test import TestCase

from backlog import servicos as backlog
from backlog.models import Equipa
from backlog.tests.base import Dados
from metricas import servicos
from metricas.api import celula
from pedidos.models import Estado, Pedido
from roadmap.models import Release


class Carga(Dados, TestCase):
    def setUp(self):
        super().setUp()
        self.sp = self.sprint()
        self.a = self.no_sprint("Exportar", 8)
        self.b = self.no_sprint("Corrigir filtro", 3)
        self.client.force_login(self.helena)

    def no_sprint(self, titulo, esforco):
        item = self.no_backlog(titulo, esforco)
        backlog.por_no_sprint(item=item, sprint=self.sp, autor=self.ricardo)
        return backlog.atribuir_equipa(item=item, equipa=self.equipa, autor=self.helena)

    def patch(self, caminho, corpo):
        return self.client.patch(caminho, corpo, "application/json")

    def test_soma_os_pontos_por_tipo_e_avisa_acima_da_capacidade(self):
        caminho = f"/api/backlog/{self.b.pedido_id}/trabalho/"
        self.assertEqual(self.patch(caminho, {"tipo": "bugs"}).status_code, 200)
        dados = self.client.get("/api/metricas/carga/").json()
        equipa = dados["equipas"][0]
        self.assertEqual((dados["sprint"], equipa["tipos"]["novo"], equipa["tipos"]["bugs"]), ("Sprint 4", 8, 3))
        self.assertEqual((equipa["total"], equipa["acima"]), (11, True))

    def test_a_capacidade_e_de_cada_equipa(self):
        self.assertEqual(self.patch(f"/api/backlog/equipas/{self.equipa.id}/", {"capacidade": 11}).status_code, 200)
        self.assertFalse(servicos.carga()["equipas"][0]["acima"])
        self.assertEqual(self.patch(f"/api/backlog/equipas/{self.equipa.id}/", {}).status_code, 400)
        self.assertEqual(self.patch(f"/api/backlog/equipas/{self.equipa.id}/", {"capacidade": -1}).status_code, 400)

    def test_o_que_ja_acabou_nao_conta(self):
        Pedido.objects.filter(pk=self.a.pedido_id).update(estado=Estado.CONCLUIDO)
        self.assertEqual(servicos.carga()["equipas"][0]["total"], 3)

    def test_so_o_gestor_de_projeto_muda(self):
        self.client.force_login(self.ricardo)
        self.assertEqual(self.patch(f"/api/backlog/equipas/{self.equipa.id}/", {"capacidade": 1}).status_code, 403)
        self.assertEqual(self.patch(f"/api/backlog/{self.b.pedido_id}/trabalho/", {"tipo": "bugs"}).status_code, 403)

    def test_tipo_que_nao_existe(self):
        self.assertEqual(self.patch(f"/api/backlog/{self.b.pedido_id}/trabalho/", {"tipo": "x"}).status_code, 400)

    def test_marcar_o_compromisso_nao_muda_o_tipo(self):
        caminho = f"/api/backlog/{self.b.pedido_id}/trabalho/"
        self.patch(caminho, {"tipo": "bugs"})
        self.assertEqual(self.patch(caminho, {"compromisso": True}).json(), {"tipo": "bugs", "compromisso": True})

    def test_sem_sprint_a_carga_e_zero(self):
        self.sp.delete()
        dados = servicos.carga()
        self.assertEqual((dados["sprint"], dados["equipas"][0]["total"], dados["itens"]), (None, 0, []))

    def test_as_consultas_nao_crescem_com_as_equipas(self):
        with self.assertNumQueries(5):
            servicos.carga()
        Equipa.objects.create(nome="Equipa B")
        with self.assertNumQueries(5):
            servicos.carga()


class Progresso(Dados, TestCase):
    def setUp(self):
        super().setUp()
        self.release = Release.objects.create(nome="1.0", inicio="2026-11-01", data_prevista=date(2026, 11, 20))
        self.feito = self.no_backlog("Feito", 2)
        Pedido.objects.filter(pk=self.feito.pedido_id).update(estado=Estado.CONCLUIDO)
        self.item = self.no_backlog("Zona do cliente", 3)
        self.release.pedidos.add(self.feito.pedido, self.item.pedido, self.aprovado("Aviso"))

    def test_percentagem_atraso_e_compromissos_primeiro(self):
        backlog.classificar_trabalho(item=self.item, autor=self.helena, compromisso=True)
        r = servicos.progresso_do_roadmap(date(2026, 11, 25))[0]
        self.assertEqual((r["progresso"], r["dias_de_atraso"], r["em_risco"]), (33, 5, True))
        self.assertEqual([p["titulo"] for p in r["por_fazer"]], ["Zona do cliente", "Aviso"])

    def test_avisa_duas_semanas_antes(self):
        self.assertTrue(servicos.progresso_do_roadmap(date(2026, 11, 6))[0]["em_risco"])
        self.assertFalse(servicos.progresso_do_roadmap(date(2026, 11, 5))[0]["em_risco"])

    def test_release_lancada_nao_esta_atrasada(self):
        Release.objects.update(lancada_em="2026-11-19")
        self.assertEqual(servicos.progresso_do_roadmap(date(2026, 12, 1))[0]["dias_de_atraso"], 0)

    def test_csv_com_o_que_falta_e_sem_formulas(self):
        Pedido.objects.filter(titulo="Aviso").update(titulo="=HYPERLINK(1)")
        resposta = self.client.get("/api/metricas/progresso.csv")
        texto = resposta.content.decode("utf-8-sig")
        self.assertIn("attachment", resposta["Content-Disposition"])
        self.assertIn(";'=HYPERLINK(1);", texto)
        self.assertNotIn("Feito;Concluído", texto)
        self.assertEqual(celula("\t@x"), "'\t@x")
        self.assertEqual(celula("Normal"), "Normal")
