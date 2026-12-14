from rest_framework import serializers

from .models import Alerta, Equipamento, Medicao, Manutencao


class EquipamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipamento
        fields = "__all__"

    def validate_tensao_nominal(self, value):
        if value <= 0:
            raise serializers.ValidationError("A tensão nominal deve ser maior que zero.")
        return value

    def validate_temperatura_maxima(self, value):
        if value <= 0:
            raise serializers.ValidationError("A temperatura máxima deve ser maior que zero.")
        return value

    def validate_corrente_maxima(self, value):
        if value <= 0:
            raise serializers.ValidationError("A corrente máxima deve ser maior que zero.")
        return value


class MedicaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicao
        fields = "__all__"

    def validate_temperatura(self, value):
        if value < 0 or value > 200:
            raise serializers.ValidationError("A temperatura deve estar entre 0 e 200 °C.")
        return value

    def validate_corrente(self, value):
        if value < 0:
            raise serializers.ValidationError("A corrente não pode ser negativa.")
        return value


class AlertaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alerta
        fields = "__all__"

class ManutencaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manutencao
        fields = "__all__"