from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AreaViewSet, CursoViewSet

router = DefaultRouter()
router.register(r"areas", AreaViewSet, basename="area")
router.register(r"cursos", CursoViewSet, basename="curso")

urlpatterns = [
    path("", include(router.urls)),
]
