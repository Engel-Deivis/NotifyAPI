from rest_framework import serializers
from .models import Notificacion

class NotificacionSerializer(serializers.ModelSerializer):
    destinatario_nombre = serializers.CharField(source='destinatario.nombre', read_only=True)
    canal_display       = serializers.CharField(source='get_canal_display',   read_only=True)
    estado_display      = serializers.CharField(source='get_estado_display',  read_only=True)

    class Meta:
        model  = Notificacion
        fields = '__all__'
        read_only_fields = ['id', 'estado', 'error', 'enviado_en', 'creado']

class EnviarNotificacionSerializer(serializers.Serializer):
    destinatario_id = serializers.IntegerField()
    canal           = serializers.ChoiceField(choices=['email', 'whatsapp'])
    plantilla_id    = serializers.IntegerField(required=False)
    asunto          = serializers.CharField(required=False, max_length=300)
    mensaje         = serializers.CharField(required=False)
    variables       = serializers.DictField(required=False, default=dict)

class EnviarMasivoSerializer(serializers.Serializer):
    destinatarios   = serializers.ListField(child=serializers.IntegerField())
    canal           = serializers.ChoiceField(choices=['email', 'whatsapp'])
    plantilla_id    = serializers.IntegerField()
    variables       = serializers.DictField(required=False, default=dict)