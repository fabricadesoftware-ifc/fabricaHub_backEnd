from rest_framework import serializers

from .models import Area, Curso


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
