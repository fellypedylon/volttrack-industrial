from django.test import TestCase
from rest_framework.test import APITestCase

from .alertas import verificar_medicao
from .models import Alerta, Equipamento, Medicao


def criar_equipamento(codigo="MT-001"):
    return Equipamento.objects.create(
        nome="Motor Teste",
        codigo=codigo,
        tipo="Motor",
        localizacao="Setor A",
        tensao_nominal=380,
        temperatura_maxima=80,
        corrente_maxima=50,
    )


class AlertasTests(TestCase):
    def test_gera_alerta_quando_temperatura_passa_do_limite(self):
        equipamento = criar_equipamento()
        medicao = Medicao.objects.create(
            equipamento=equipamento, temperatura=90, corrente=30
        )

        alertas = verificar_medicao(medicao)

        self.assertEqual(len(alertas), 1)
        self.assertEqual(alertas[0].tipo, "Temperatura")

    def test_nao_gera_alerta_dentro_dos_limites(self):
        equipamento = criar_equipamento()
        medicao = Medicao.objects.create(
            equipamento=equipamento, temperatura=60, corrente=30
        )

        alertas = verificar_medicao(medicao)

        self.assertEqual(len(alertas), 0)


class MedicaoApiTests(APITestCase):
    def setUp(self):
        self.equipamento = criar_equipamento()

    def test_recusa_temperatura_absurda(self):
        resposta = self.client.post(
            "/api/medicoes/",
            {"equipamento": self.equipamento.id, "temperatura": 250, "corrente": 30},
            format="json",
        )

        self.assertEqual(resposta.status_code, 400)

    def test_post_acima_do_limite_gera_alerta(self):
        resposta = self.client.post(
            "/api/medicoes/",
            {"equipamento": self.equipamento.id, "temperatura": 95, "corrente": 30},
            format="json",
        )

        self.assertEqual(resposta.status_code, 201)
        self.assertEqual(Alerta.objects.count(), 1)

    def test_filtra_medicoes_por_equipamento(self):
        outro = criar_equipamento("MT-002")
        Medicao.objects.create(equipamento=self.equipamento, temperatura=50, corrente=20)
        Medicao.objects.create(equipamento=outro, temperatura=50, corrente=20)

        resposta = self.client.get(f"/api/medicoes/?equipamento={self.equipamento.id}")

        self.assertEqual(len(resposta.data), 1)