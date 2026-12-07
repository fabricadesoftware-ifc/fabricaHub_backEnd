from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    AreaViewSet,
    CursoViewSet,
    FuncaoViewSet,
    LabelViewSet,
    PrioridadeViewSet,
    TecnologiaViewSet,
)

router = DefaultRouter()
router.register(r"areas", AreaViewSet, basename="area")
router.register(r"cursos", CursoViewSet, basename="curso")
router.register(r"funcoes", FuncaoViewSet, basename="funcao")
router.register(r"prioridades", PrioridadeViewSet, basename="prioridade")
router.register(r"labels", LabelViewSet, basename="label")
router.register(r"tecnologias", TecnologiaViewSet, basename="tecnologia")

urlpatterns = [
    path("", include(router.urls)),
]
