from django.db.models import Avg
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Alerta, Equipamento, Medicao
from .serializers import AlertaSerializer, EquipamentoSerializer, MedicaoSerializer


class EquipamentoViewSet(viewsets.ModelViewSet):
    queryset = Equipamento.objects.all()
    serializer_class = EquipamentoSerializer


class MedicaoViewSet(viewsets.ModelViewSet):
    queryset = Medicao.objects.all().order_by("-data_hora")
    serializer_class = MedicaoSerializer


class AlertaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Alerta.objects.all().order_by("-criado_em")
    serializer_class = AlertaSerializer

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