from django.db.models.signals import post_save
from django.dispatch import receiver

from .alertas import verificar_medicao
from .models import Medicao


@receiver(post_save, sender=Medicao)
def gerar_alertas(sender, instance, **kwargs):
    verificar_medicao(instance)