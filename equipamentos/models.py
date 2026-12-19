from django.db import models


class Equipamento(models.Model):
    nome = models.CharField("Nome", max_length=100)
    codigo = models.CharField("Código", max_length=20, unique=True)
    tipo = models.CharField("Tipo", max_length=50)
    localizacao = models.CharField("Localização", max_length=100)
    tensao_nominal = models.DecimalField(
        "Tensão nominal (V)", max_digits=8, decimal_places=2
    )
    status = models.CharField("Status", max_length=20, default="operando")
    temperatura_maxima = models.DecimalField(
        "Temperatura máxima (°C)", max_digits=5, decimal_places=2, default=80
    )
    corrente_maxima = models.DecimalField(
        "Corrente máxima (A)", max_digits=6, decimal_places=2, default=50
    )

    class Meta:
        verbose_name = "Equipamento"
        verbose_name_plural = "Equipamentos"

    def __str__(self):
        return f"{self.codigo} - {self.nome} ({self.tipo})"


class Medicao(models.Model):
    equipamento = models.ForeignKey(
        Equipamento,
        on_delete=models.CASCADE,
        related_name="medicoes",
        verbose_name="Equipamento",
    )
    temperatura = models.DecimalField(
        "Temperatura (°C)", max_digits=5, decimal_places=2
    )
    corrente = models.DecimalField("Corrente (A)", max_digits=6, decimal_places=2)
    data_hora = models.DateTimeField("Data e hora", auto_now_add=True)

    class Meta:
        verbose_name = "Medição"
        verbose_name_plural = "Medições"

    def __str__(self):
        return f"Medição de {self.equipamento.codigo} em {self.data_hora:%d/%m %H:%M}"


class Alerta(models.Model):
    medicao = models.ForeignKey(
        Medicao,
        on_delete=models.CASCADE,
        related_name="alertas",
        verbose_name="Medição",
    )
    tipo = models.CharField("Tipo", max_length=30)
    mensagem = models.CharField("Mensagem", max_length=200)
    criado_em = models.DateTimeField("Criado em", auto_now_add=True)

    class Meta:
        verbose_name = "Alerta"
        verbose_name_plural = "Alertas"

    def __str__(self):
        return f"{self.tipo} - {self.medicao}"


class Manutencao(models.Model):
    equipamento = models.ForeignKey(
        Equipamento,
        on_delete=models.CASCADE,
        related_name="manutencoes",
        verbose_name="Equipamento",
    )
    descricao = models.CharField("Descrição", max_length=200)
    responsavel = models.CharField("Responsável", max_length=100)
    data = models.DateField("Data")
    concluida = models.BooleanField("Concluída", default=False)

    class Meta:
        verbose_name = "Manutenção"
        verbose_name_plural = "Manutenções"

    def __str__(self):
        return f"{self.equipamento.codigo} - {self.descricao}"