from django.contrib import admin

from .models import Alerta, Equipamento, Manutencao, Medicao

admin.site.site_header = "VoltTrack - Administração"
admin.site.site_title = "VoltTrack"
admin.site.index_title = "Painel de monitoramento"


@admin.register(Equipamento)
class EquipamentoAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nome", "tipo", "localizacao", "tensao_nominal", "status")
    list_filter = ("tipo", "status", "localizacao")
    search_fields = ("codigo", "nome", "localizacao")
    ordering = ("codigo",)


@admin.register(Medicao)
class MedicaoAdmin(admin.ModelAdmin):
    list_display = ("equipamento", "temperatura", "corrente", "data_hora")
    list_filter = ("equipamento", "data_hora")
    search_fields = ("equipamento__codigo", "equipamento__nome")
    date_hierarchy = "data_hora"
    list_select_related = ("equipamento",)
    ordering = ("-data_hora",)


@admin.register(Alerta)
class AlertaAdmin(admin.ModelAdmin):
    list_display = ("tipo", "equipamento", "mensagem", "criado_em")
    list_filter = ("tipo", "criado_em")
    search_fields = ("mensagem", "medicao__equipamento__codigo")
    date_hierarchy = "criado_em"
    list_select_related = ("medicao__equipamento",)
    ordering = ("-criado_em",)

    @admin.display(description="Equipamento", ordering="medicao__equipamento__codigo")
    def equipamento(self, obj):
        return obj.medicao.equipamento


@admin.register(Manutencao)
class ManutencaoAdmin(admin.ModelAdmin):
    list_display = ("equipamento", "descricao", "responsavel", "data", "concluida")
    list_filter = ("concluida", "data", "equipamento")
    search_fields = ("descricao", "responsavel", "equipamento__codigo")
    date_hierarchy = "data"
    list_select_related = ("equipamento",)
    ordering = ("-data",)