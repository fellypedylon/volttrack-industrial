from django.contrib import admin
from .models import Equipamento, Medicao, Alerta, Manutencao


admin.site.register(Equipamento)
admin.site.register(Medicao)
admin.site.register(Alerta)
admin.site.register(Manutencao)


