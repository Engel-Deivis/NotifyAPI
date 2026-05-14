from rest_framework import viewsets, filters
from drf_spectacular.utils import extend_schema
from .models import Plantilla
from .serializers import PlantillaSerializer

@extend_schema(tags=['Plantillas'])
class PlantillaViewSet(viewsets.ModelViewSet):
    queryset         = Plantilla.objects.filter(activa=True)
    serializer_class = PlantillaSerializer
    filter_backends  = [filters.SearchFilter]
    search_fields    = ['nombre', 'canal']