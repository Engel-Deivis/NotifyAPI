from rest_framework import serializers
from .models import Plantilla

class PlantillaSerializer(serializers.ModelSerializer):
    canal_display = serializers.CharField(source='get_canal_display', read_only=True)

    class Meta:
        model  = Plantilla
        fields = '__all__'
        read_only_fields = ['id', 'creado']