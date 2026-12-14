from django.db.models import Avg
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .alertas import verificar_medicao
from .models import Alerta, Equipamento, Manutencao, Medicao
from .serializers import (
    AlertaSerializer,
    EquipamentoSerializer,
    ManutencaoSerializer,
    MedicaoSerializer,
)


class EquipamentoViewSet(viewsets.ModelViewSet):
    queryset = Equipamento.objects.all()
    serializer_class = EquipamentoSerializer


class MedicaoViewSet(viewsets.ModelViewSet):
    queryset = Medicao.objects.all().order_by("-data_hora")
    serializer_class = MedicaoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        equipamento = self.request.query_params.get("equipamento")
        if equipamento:
            queryset = queryset.filter(equipamento_id=equipamento)
        return queryset

    def perform_create(self, serializer):
        medicao = serializer.save()
        verificar_medicao(medicao)


class AlertaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Alerta.objects.all().order_by("-criado_em")
    serializer_class = AlertaSerializer

class ManutencaoViewSet(viewsets.ModelViewSet):
    queryset = Manutencao.objects.all().order_by("-data")
    serializer_class = ManutencaoSerializer

@api_view(["GET"])
def indicadores(request):
    media = Medicao.objects.aggregate(media=Avg("temperatura"))["media"]

    return Response(
        {
            "total_equipamentos": Equipamento.objects.count(),
            "total_medicoes": Medicao.objects.count(),
            "total_alertas": Alerta.objects.count(),
            "temperatura_media": round(media, 2) if media else None,
        }
    )