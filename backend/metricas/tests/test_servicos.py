"""Testes do módulo metricas."""
from datetime import date, datetime, timedelta

from django.test import TestCase
from django.utils import timezone

from backlog.tests.base import Dados
from metricas import servicos
from pedidos import servicos as pedidos
from pedidos.models import Estado, MudancaEstado, Pedido
from roadmap import servicos as roadmap

AGORA = timezone.make_aware(datetime(2026, 11, 20, 12, 0))


def em(pedido, para, dias_atras):
    """Põe a data da última mudança para `para` a `dias_atras` dias de AGORA."""
    MudancaEstado.objects.filter(pedido=pedido, para=para).update(quando=AGORA - timedelta(days=dias_atras))


class Metricas(Dados, TestCase):
    def concluir(self, pedido):
        for para, quem in [(Estado.EM_DESENVOLVIMENTO, self.diogo), (Estado.EM_REVISAO, self.diogo),
                           (Estado.CONCLUIDO, self.ricardo)]:
            pedidos.mudar_estado(pedido=pedido, para=para, autor=quem)

    def test_conta_submetidos_aprovados_e_rejeitados(self):
        self.aprovado("Aprovado")
        rejeitado = pedidos.criar_pedido(autor=self.sofia, titulo="Rejeitado", descricao="x", categoria=self.cat)
        pedidos.mudar_estado(pedido=rejeitado, para=Estado.EM_ANALISE, autor=self.marta)
        pedidos.mudar_estado(pedido=rejeitado, para=Estado.REJEITADO, autor=self.marta, motivo="Fora do âmbito")
        dados = servicos.metricas(90)
        self.assertEqual((dados["submetidos"], dados["aprovados"], dados["rejeitados"]), (2, 1, 1))

    def test_as_consultas_nao_crescem_com_os_pedidos_concluidos(self):
        for titulo in ("Um", "Dois", "Três"):
            self.concluir(self.aprovado(titulo))
        with self.assertNumQueries(2):
            servicos.tempos(timezone.now() - timedelta(days=1))

    def test_lead_time_e_cycle_time_em_dias(self):
        pedido = self.aprovado("Exportar")
        self.concluir(pedido)
        Pedido.objects.filter(pk=pedido.pk).update(criado_em=AGORA - timedelta(days=10))
        em(pedido, Estado.EM_DESENVOLVIMENTO, 4)
        em(pedido, Estado.CONCLUIDO, 0)
        lead, cycle = servicos.tempos(AGORA - timedelta(days=90))
        self.assertEqual((lead, cycle), (10.0, 4.0))

    def test_sem_concluidos_os_tempos_ficam_vazios(self):
        self.aprovado("Por fazer")
        self.assertEqual(servicos.tempos(AGORA - timedelta(days=90)), (None, None))

    def test_paradas_ha_mais_de_tres_dias(self):
        parado, recente = self.aprovado("Parado"), self.aprovado("Recente")
        MudancaEstado.objects.filter(pedido=parado).update(quando=AGORA - timedelta(days=5))
        MudancaEstado.objects.filter(pedido=recente).update(quando=AGORA - timedelta(days=1))
        self.assertEqual([(p["titulo"], p["dias"]) for p in servicos.paradas(AGORA)], [("Parado", 5)])

    def test_funcionalidades_por_release(self):
        release = roadmap.criar_release(
            autor=self.marta, nome="Release 1.0", inicio=date(2026, 11, 2), data_prevista=date(2026, 11, 27)
        )
        roadmap.por_na_release(release=release, pedido=self.aprovado("Exportar"), autor=self.marta)
        self.assertEqual(servicos.por_release()[0]["total"], 1)

    def test_seis_meses_no_grafico_o_atual_no_fim(self):
        self.aprovado("Este mês")
        meses = servicos.por_mes(timezone.now())
        self.assertEqual(len(meses), 6)
        self.assertEqual(meses[-1]["submetidos"], 1)
        self.assertEqual(sum(m["submetidos"] for m in meses), 1)
