from rest_framework import serializers

from .models import Area, Curso, Funcao, Label, Prioridade, Tecnologia


class AreaSerializer(serializers.ModelSerializer):
    """Serializer para o model Area."""

    class Meta:
        model = Area
        fields = "__all__"


class CursoSerializer(serializers.ModelSerializer):
    """Serializer para o model Curso."""

    class Meta:
        model = Curso
        fields = "__all__"


class FuncaoSerializer(serializers.ModelSerializer):
    """Serializer para o model Funcao."""

    class Meta:
        model = Funcao
        fields = "__all__"


class PrioridadeSerializer(serializers.ModelSerializer):
    """Serializer para o model Prioridade."""

    class Meta:
        model = Prioridade
        fields = "__all__"


class LabelSerializer(serializers.ModelSerializer):
    """Serializer para o model Label."""

    class Meta:
        model = Label
        fields = "__all__"


class TecnologiaSerializer(serializers.ModelSerializer):
    """Serializer para o model Tecnologia."""

    class Meta:
        model = Tecnologia
        fields = "__all__"
