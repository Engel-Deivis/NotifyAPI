from rest_framework import serializers
from .models import Destinatario

class DestinatarioSerializer(serializers.ModelSerializer):
    total_notificaciones = serializers.SerializerMethodField()

    class Meta:
        model  = Destinatario
        fields = '__all__'
        read_only_fields = ['id', 'creado']

    def get_total_notificaciones(self, obj):
        return obj.notificaciones.count()