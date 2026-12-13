from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AlertaViewSet, EquipamentoViewSet, MedicaoViewSet, indicadores

router = DefaultRouter()
router.register("equipamentos", EquipamentoViewSet)
router.register("medicoes", MedicaoViewSet)
router.register("alertas", AlertaViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("indicadores/", indicadores),
]