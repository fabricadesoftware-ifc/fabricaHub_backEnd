from rest_framework import viewsets

from .models import Area, Curso, Funcao, Label, Prioridade, Tecnologia
from .serializers import (
    AreaSerializer,
    CursoSerializer,
    FuncaoSerializer,
    LabelSerializer,
    PrioridadeSerializer,
    TecnologiaSerializer,
)


class AreaViewSet(viewsets.ModelViewSet):
    """CRUD completo para Area."""

    queryset = Area.objects.all()
    serializer_class = AreaSerializer


class CursoViewSet(viewsets.ModelViewSet):
    """CRUD completo para Curso."""

    queryset = Curso.objects.select_related("id_area").all()
    serializer_class = CursoSerializer


class FuncaoViewSet(viewsets.ModelViewSet):
    """CRUD completo para Funcao."""

    queryset = Funcao.objects.all()
    serializer_class = FuncaoSerializer


class PrioridadeViewSet(viewsets.ModelViewSet):
    """CRUD completo para Prioridade."""

    queryset = Prioridade.objects.all()
    serializer_class = PrioridadeSerializer


class LabelViewSet(viewsets.ModelViewSet):
    """CRUD completo para Label."""

    queryset = Label.objects.all()
    serializer_class = LabelSerializer


class TecnologiaViewSet(viewsets.ModelViewSet):
    """CRUD completo para Tecnologia."""

    queryset = Tecnologia.objects.all()
    serializer_class = TecnologiaSerializer
