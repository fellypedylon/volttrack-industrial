from django.db import models


class Equipamento(models.Model):
    nome = models.CharField(max_length=100)
    codigo = models.CharField(max_length=20, unique=True)
    tipo = models.CharField(max_length=50)
    localizacao = models.CharField(max_length=100)
    tensao_nominal = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=20, default="operando")
    temperatura_maxima = models.DecimalField(max_digits=5, decimal_places=2, default=80)
    corrente_maxima = models.DecimalField(max_digits=6, decimal_places=2, default=50)

    def __str__(self):
        return f"{self.codigo} - {self.nome} ({self.tipo})"


class Medicao(models.Model):
    equipamento = models.ForeignKey(
        Equipamento,
        on_delete=models.CASCADE,
        related_name="medicoes",
    )
    temperatura = models.DecimalField(max_digits=5, decimal_places=2)
    corrente = models.DecimalField(max_digits=6, decimal_places=2)
    data_hora = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Medição"
        verbose_name_plural = "Medições"

    def __str__(self):
        return f"Medicao de {self.equipamento.codigo} em {self.data_hora:%d/%m %H:%M}"


class Alerta(models.Model):
    medicao = models.ForeignKey(
        Medicao,
        on_delete=models.CASCADE,
        related_name="alertas",
    )
    tipo = models.CharField(max_length=30)
    mensagem = models.CharField(max_length=200)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo} - {self.medicao}"

class Manutencao(models.Model):
    equipamento = models.ForeignKey(
        Equipamento,
        on_delete=models.CASCADE,
        related_name="manutencoes",
    )
    descricao = models.CharField(max_length=200)
    responsavel = models.CharField(max_length=100)
    data = models.DateField()
    concluida = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Manutencao"
        verbose_name_plural = "Manutencoes"

    def __str__(self):
        return f"{self.equipamento.codigo} - {self.descricao}"