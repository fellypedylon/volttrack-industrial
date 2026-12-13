from rest_framework import serializers

from .models import Alerta, Equipamento, Medicao

class EquipamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipamento
        fields = '__all__'

class MedicaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicao
        fields = '__all__'

class AlertaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alerta
        fields = '__all__'