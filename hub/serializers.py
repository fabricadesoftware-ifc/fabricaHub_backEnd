from rest_framework import serializers

from .models import Area


class AreaSerializer(serializers.ModelSerializer):
    """Serializer para o model Area."""

    class Meta:
        model = Area
        fields = "__all__"
