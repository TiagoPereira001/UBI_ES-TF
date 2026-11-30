"""Endpoints HTTP do módulo backlog."""
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from pedidos.models import Pedido

from . import servicos
from .models import Equipa, ItemBacklog, Sprint
from .serializers import (
    AtribuirEquipaSerializer,
    CapacidadeSerializer,
    EquipaSerializer,
    ItemSerializer,
    PedidoSerializer,
    SprintSerializer,
    TrabalhoSerializer,
)


def itens(lista, request):
    """Itens do sprint para o quadro Kanban."""
    return ItemSerializer(lista, many=True, context={"request": request}).data


class EquipaLista(generics.ListAPIView):
    """Lista das equipas de desenvolvimento."""
    permission_classes = []
    queryset = Equipa.objects.all()
    serializer_class = EquipaSerializer
    pagination_class = None


class ProductBacklog(APIView):
    """O product backlog, pela ordem do Product Owner, e acrescentar pedidos aprovados (US-10)."""

    def get(self, request):
        return Response({"itens": itens(servicos.product_backlog(), request)})

    def post(self, request):
        entrada = PedidoSerializer(data=request.data)
        entrada.is_valid(raise_exception=True)
        pedido = generics.get_object_or_404(Pedido, pk=entrada.validated_data["pedido"])
        servicos.acrescentar_ao_backlog(pedido=pedido, autor=request.user)
        return Response({"itens": itens(servicos.product_backlog(), request)}, status=status.HTTP_201_CREATED)


class AtribuirEquipa(APIView):
    """Atribui um pedido do backlog a uma equipa."""
    permission_classes = [IsAuthenticated]

    def patch(self, request, pedido):
        item = generics.get_object_or_404(ItemBacklog, pedido_id=pedido)
        entrada = AtribuirEquipaSerializer(data=request.data)
        entrada.is_valid(raise_exception=True)
        servicos.atribuir_equipa(item=item, autor=request.user, equipa=entrada.validated_data["equipa"])
        return Response(ItemSerializer(item, context={"request": request}).data)


class Capacidade(APIView):
    """A capacidade de uma equipa, em pontos por sprint (US-28)."""

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        equipa = generics.get_object_or_404(Equipa, pk=pk)
        entrada = CapacidadeSerializer(data=request.data)
        entrada.is_valid(raise_exception=True)
        servicos.mudar_capacidade(equipa=equipa, autor=request.user, **entrada.validated_data)
        return Response({"id": equipa.id, "capacidade": equipa.capacidade})


class Trabalho(APIView):
    """O tipo de trabalho e se é um compromisso com um cliente."""

    permission_classes = [IsAuthenticated]

    def patch(self, request, pedido):
        item = generics.get_object_or_404(ItemBacklog, pedido_id=pedido)
        # partial: só muda o que vier no pedido.
        entrada = TrabalhoSerializer(data=request.data, partial=True)
        entrada.is_valid(raise_exception=True)
        servicos.classificar_trabalho(item=item, autor=request.user, **entrada.validated_data)
        return Response(TrabalhoSerializer(item).data)


class SprintLista(generics.ListAPIView):
    """Os sprints que ainda não fecharam, e criar um sprint novo (US-11)."""

    serializer_class = SprintSerializer
    pagination_class = None

    def get_queryset(self):
        return Sprint.objects.exclude(estado="fechado")

    def post(self, request):
        entrada = SprintSerializer(data=request.data)
        entrada.is_valid(raise_exception=True)
        sprint = servicos.criar_sprint(autor=request.user, **entrada.validated_data)
        return Response(SprintSerializer(sprint).data, status=status.HTTP_201_CREATED)


def detalhe_do_sprint(sprint, request):
    """Detalhe serializado de um sprint."""
    dados = SprintSerializer(sprint).data
    dados["itens"] = itens(sprint.itens.select_related("pedido__estimativa", "equipa"), request)
    return dados


class SprintDetalhe(APIView):
    """Detalhe de um sprint e itens que tem."""
    def get(self, request, pk):
        return Response(detalhe_do_sprint(generics.get_object_or_404(Sprint, pk=pk), request))


class ItensDoSprint(APIView):
    """Pôr um item do product backlog no sprint, ou tirá-lo."""

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        sprint = generics.get_object_or_404(Sprint, pk=pk)
        entrada = PedidoSerializer(data=request.data)
        entrada.is_valid(raise_exception=True)
        item = generics.get_object_or_404(ItemBacklog, pedido_id=entrada.validated_data["pedido"])
        servicos.por_no_sprint(item=item, sprint=sprint, autor=request.user)
        return Response(detalhe_do_sprint(sprint, request))

    def delete(self, request, pk, pedido):
        sprint = generics.get_object_or_404(Sprint, pk=pk)
        item = generics.get_object_or_404(ItemBacklog, pedido_id=pedido, sprint=sprint)
        servicos.tirar_do_sprint(item=item, autor=request.user)
        return Response(detalhe_do_sprint(sprint, request))


class ComecarSprint(APIView):
    """Passa o sprint de planeado para em curso."""
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        sprint = generics.get_object_or_404(Sprint, pk=pk)
        servicos.comecar_sprint(sprint=sprint, autor=request.user)
        return Response(detalhe_do_sprint(sprint, request))


class FecharSprint(APIView):
    """Fecha o sprint e arquiva o trabalho."""
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        sprint = generics.get_object_or_404(Sprint, pk=pk)
        voltaram = servicos.fechar_sprint(sprint=sprint, autor=request.user)
        return Response({"voltaram_ao_backlog": voltaram, "sprint": SprintSerializer(sprint).data})


class Quadro(APIView):
    """Quadro do sprint (ecrã 07): uma coluna por estado, com filtro por equipa."""

    def get(self, request, pk):
        sprint = generics.get_object_or_404(Sprint, pk=pk)
        equipa = request.query_params.get("equipa", "")
        if equipa and not (equipa.isascii() and equipa.isdigit() and len(equipa) < 10):
            return Response({"erro": "Essa equipa não existe."}, status=status.HTTP_400_BAD_REQUEST)
        colunas = servicos.quadro(sprint, equipa)
        return Response(
            {
                "sprint": SprintSerializer(sprint).data,
                "colunas": [
                    {"estado": estado, "nome": estado.label, "itens": itens(lista, request)}
                    for estado, lista in colunas.items()
                ],
            }
        )
