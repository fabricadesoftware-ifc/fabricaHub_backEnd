from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AreaViewSet, CursoViewSet, FuncaoViewSet, PrioridadeViewSet

router = DefaultRouter()
router.register(r"areas", AreaViewSet, basename="area")
router.register(r"cursos", CursoViewSet, basename="curso")
router.register(r"funcoes", FuncaoViewSet, basename="funcao")
router.register(r"prioridades", PrioridadeViewSet, basename="prioridade")

urlpatterns = [
    path("", include(router.urls)),
]
