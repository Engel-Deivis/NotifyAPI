from rest_framework import viewsets, filters
from drf_spectacular.utils import extend_schema
from .models import Destinatario
from .serializers import DestinatarioSerializer

@extend_schema(tags=['Destinatarios'])
class DestinatarioViewSet(viewsets.ModelViewSet):
    queryset         = Destinatario.objects.filter(activo=True)
    serializer_class = DestinatarioSerializer
    filter_backends  = [filters.SearchFilter]
    search_fields    = ['nombre', 'email', 'empresa']