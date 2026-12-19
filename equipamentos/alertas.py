from .models import Alerta

def verificar_medicao(medicao):
    equipamento = medicao.equipamento
    alertas = []
    medicao.alertas.all().delete()

    if medicao.temperatura > equipamento.temperatura_maxima:
        alertas.append(
            Alerta.objects.create(
                medicao=medicao,
                tipo="Temperatura",
                mensagem=f"Temperatura {medicao.temperatura}°C excede o limite de {equipamento.temperatura_maxima}°C.",
            )
        )
    if medicao.corrente > equipamento.corrente_maxima:
        alertas.append(
            Alerta.objects.create(
                medicao=medicao,
                tipo="Corrente",
                mensagem=f"Corrente {medicao.corrente} acima do limite de {equipamento.corrente_maxima}.",
            )
        )
    return alertas
        