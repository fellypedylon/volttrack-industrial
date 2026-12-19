from django.apps import AppConfig


class EquipamentosConfig(AppConfig):
    name = 'equipamentos'
    def ready(self):
        from .import signals # noqa: F401
