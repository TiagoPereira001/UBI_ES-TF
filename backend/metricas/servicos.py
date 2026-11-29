"""Métricas do dashboard (US-25, US-26 e US-27).

Este módulo não tem tabelas: calcula tudo a partir do que os outros já guardam, sobretudo o histórico
de estados dos pedidos. Assim os números nunca ficam desatualizados nem se escrevem à mão (Helena).
"""

from datetime import datetime, timedelta

from django.utils import timezone

from pedidos.models import Estado, MudancaEstado, Pedido
from roadmap import servicos as roadmap

PERIODOS = [30, 90, 365]
DIAS_PARADO = 3
MESES_NO_GRAFICO = 6


def _dias(inicio, fim):
    return (fim - inicio).total_seconds() / 86400


def _media(valores):
    return round(sum(valores) / len(valores), 1) if valores else None


def tempos(desde):
    """Lead time e cycle time médios, em dias, dos pedidos concluídos desde a data dada.

    Lead time: do dia do pedido até Concluído. Cycle time: da primeira vez Em desenvolvimento até Concluído.
    """
    lead, cycle = [], []
    concluidos = MudancaEstado.objects.filter(para=Estado.CONCLUIDO, quando__gte=desde).select_related("pedido")
    for fim in concluidos:
        lead.append(_dias(fim.pedido.criado_em, fim.quando))
        inicio = fim.pedido.historico.filter(para=Estado.EM_DESENVOLVIMENTO).first()
        if inicio:
            cycle.append(_dias(inicio.quando, fim.quando))
    return _media(lead), _media(cycle)


def por_mes(agora):
    """Pedidos submetidos em cada um dos últimos seis meses, do mais antigo para o atual."""
    local = timezone.localtime(agora)
    meses = []
    for atras in range(MESES_NO_GRAFICO - 1, -1, -1):
        ano, mes = divmod(local.year * 12 + local.month - 1 - atras, 12)
        meses.append((ano, mes + 1))
    contagem = dict.fromkeys(meses, 0)
    primeiro = timezone.make_aware(datetime(*meses[0], 1))
    for criado in Pedido.objects.filter(criado_em__gte=primeiro).values_list("criado_em", flat=True):
        local_criado = timezone.localtime(criado)
        chave = (local_criado.year, local_criado.month)
        if chave in contagem:
            contagem[chave] += 1
    return [{"ano": ano, "mes": mes, "submetidos": n} for (ano, mes), n in contagem.items()]


def por_release():
    """Quantas funcionalidades leva cada release (US-26)."""
    return [
        {"id": r.id, "nome": r.nome, "estado": roadmap.estado(r), "total": r.pedidos.count()} for r in roadmap.roadmap()
    ]


def paradas(agora):
    """Pedidos em curso cujo estado não muda há mais de três dias (Helena)."""
    resultado = []
    em_curso = Pedido.objects.exclude(estado__in=[Estado.NOVO, Estado.CONCLUIDO, Estado.REJEITADO])
    for pedido in em_curso.prefetch_related("historico"):
        ultima = list(pedido.historico.all())[-1:]
        if not ultima:
            continue
        dias = int(_dias(ultima[0].quando, agora))
        if dias > DIAS_PARADO:
            resultado.append(
                {"id": pedido.id, "titulo": pedido.titulo, "estado_nome": pedido.get_estado_display(), "dias": dias}
            )
    return sorted(resultado, key=lambda p: -p["dias"])


def metricas(dias=90, agora=None):
    agora = agora or timezone.now()
    desde = agora - timedelta(days=dias)
    mudancas = MudancaEstado.objects.filter(quando__gte=desde)
    submetidos = Pedido.objects.filter(criado_em__gte=desde).count()
    aprovados = mudancas.filter(para=Estado.APROVADO).values("pedido").distinct().count()
    rejeitados = mudancas.filter(para=Estado.REJEITADO).values("pedido").distinct().count()
    lead, cycle = tempos(desde)
    return {
        "dias": dias,
        "submetidos": submetidos,
        "aprovados": aprovados,
        "rejeitados": rejeitados,
        "lead_time_dias": lead,
        "cycle_time_dias": cycle,
        "por_mes": por_mes(agora),
        "por_release": por_release(),
        "paradas": paradas(agora),
    }
