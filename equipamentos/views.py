from rest_framework import viewsets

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