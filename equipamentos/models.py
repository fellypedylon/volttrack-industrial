from django.db import models

class Equipamento(models.Model):
    nome = models.CharField(max_length=100)
    codigo = models.CharField(max_length=20, unique=True)
    tipo = models.CharField(max_length=50)
    localizacao = models.CharField(max_length=100)
    tensao_nominal = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=20, default= "operando")

def __str__(self):
    return f"{self.codigo} - {self.nome} ({self.tipo})"

class Medicao(models.Model):
    equipamento = models.ForeignKey(
        Equipamento,
        on_delete=models.CASCADE,
        related_name='medicoes'
    )
    temperatura = models.DecimalField(max_digits=5, decimal_places=2)
    corrente = models.DecimalField(max_digits=5, decimal_places=2)
    data_hora = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Medicao de {self.equipamento.codigo} em {self.data_hora:%d/%m %H:%M}"