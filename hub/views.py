from rest_framework import viewsets

from .models import Area, Curso
from .serializers import AreaSerializer, CursoSerializer


class AreaViewSet(viewsets.ModelViewSet):
    """CRUD completo para Area."""

    queryset = Area.objects.all()
    serializer_class = AreaSerializer


class CursoViewSet(viewsets.ModelViewSet):
    """CRUD completo para Curso."""

    queryset = Curso.objects.select_related("id_area").all()
    serializer_class = CursoSerializer
