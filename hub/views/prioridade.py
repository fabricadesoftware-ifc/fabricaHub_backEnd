from rest_framework.viewsets import ModelViewSet

from serializers import PrioridadeSerializer
from models import Prioridade

class PrioridadeViewSet(ModelViewSet):
    queryset = Prioridade.objects.all()
    serializer_class = PrioridadeSerializer

