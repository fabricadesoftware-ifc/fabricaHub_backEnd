from rest_framework.serializers import ModelSerializer

from models import Prioridade

class PrioridadeSerializer(ModelSerializer):
    class Meta:
        model = Prioridade
        fields = [
            "descricao",
            "cor"
        ]