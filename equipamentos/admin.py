from django.contrib import admin
from .models import Equipamento, Medicao, Alerta


admin.site.register(Equipamento)
admin.site.register(Medicao)
admin.site.register(Alerta)


