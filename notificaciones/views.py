from rest_framework import viewsets, status, filters
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiExample
from django.utils import timezone
from .models import Notificacion
from .serializers import NotificacionSerializer, EnviarNotificacionSerializer, EnviarMasivoSerializer
from .utils.email import enviar_email
from .utils.whatsapp import enviar_whatsapp
from destinatarios.models import Destinatario
from plantillas.models import Plantilla

def procesar_envio(notif):
    resultado = None
    if notif.canal == 'email':
        resultado = enviar_email(notif.destinatario.email, notif.asunto, notif.mensaje)
    elif notif.canal == 'whatsapp':
        resultado = enviar_whatsapp(notif.destinatario.telefono, notif.mensaje)

    if resultado and resultado['ok']:
        notif.estado    = 'enviado'
        notif.enviado_en = timezone.now()
    else:
        notif.estado = 'fallido'
        notif.error  = resultado.get('error', 'Error desconocido') if resultado else 'Sin resultado'
    notif.save()
    return resultado

@extend_schema(tags=['Notificaciones'])
class NotificacionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset         = Notificacion.objects.all()
    serializer_class = NotificacionSerializer
    filter_backends  = [filters.SearchFilter]
    search_fields    = ['destinatario__nombre', 'canal', 'estado']

    @extend_schema(
        summary='Enviar notificación individual',
        request=EnviarNotificacionSerializer,
        examples=[
            OpenApiExample('Email con plantilla', value={
                'destinatario_id': 1,
                'canal':           'email',
                'plantilla_id':    1,
                'variables':       { 'nombre': 'Ángel', 'mensaje': 'Tu cita es mañana a las 9am' }
            }),
            OpenApiExample('WhatsApp directo', value={
                'destinatario_id': 1,
                'canal':           'whatsapp',
                'mensaje':         'Hola Ángel, tu cita está confirmada para mañana.'
            }),
        ]
    )
    @action(detail=False, methods=['post'])
    def enviar(self, request):
        serializer = EnviarNotificacionSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'ok': False, 'errores': serializer.errors}, status=400)

        data = serializer.validated_data

        try:
            destinatario = Destinatario.objects.get(pk=data['destinatario_id'])
        except Destinatario.DoesNotExist:
            return Response({'ok': False, 'error': 'Destinatario no encontrado'}, status=404)

        # Resolver mensaje
        mensaje = data.get('mensaje', '')
        asunto  = data.get('asunto', 'Notificación')

        if data.get('plantilla_id'):
            try:
                plantilla = Plantilla.objects.get(pk=data['plantilla_id'])
                mensaje   = plantilla.renderizar(data.get('variables', {}))
                asunto    = plantilla.asunto or asunto
            except Plantilla.DoesNotExist:
                return Response({'ok': False, 'error': 'Plantilla no encontrada'}, status=404)

        if not mensaje:
            return Response({'ok': False, 'error': 'mensaje o plantilla_id requerido'}, status=400)

        notif = Notificacion.objects.create(
            destinatario = destinatario,
            canal        = data['canal'],
            asunto       = asunto,
            mensaje      = mensaje,
        )

        resultado = procesar_envio(notif)

        return Response({
            'ok':             notif.estado == 'enviado',
            'notificacion_id': notif.id,
            'estado':         notif.estado,
            'canal':          notif.canal,
            'destinatario':   destinatario.nombre,
        }, status=200 if notif.estado == 'enviado' else 207)

    @extend_schema(
        summary='Envío masivo con plantilla',
        request=EnviarMasivoSerializer,
        examples=[
            OpenApiExample('Envío masivo', value={
                'destinatarios': [1, 2, 3],
                'canal':         'email',
                'plantilla_id':  1,
                'variables':     { 'mensaje': 'Recordatorio de cita mañana' }
            })
        ]
    )
    @action(detail=False, methods=['post'])
    def enviar_masivo(self, request):
        serializer = EnviarMasivoSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'ok': False, 'errores': serializer.errors}, status=400)

        data = serializer.validated_data

        try:
            plantilla = Plantilla.objects.get(pk=data['plantilla_id'])
        except Plantilla.DoesNotExist:
            return Response({'ok': False, 'error': 'Plantilla no encontrada'}, status=404)

        resultados = []
        for dest_id in data['destinatarios']:
            try:
                destinatario = Destinatario.objects.get(pk=dest_id)
                variables    = {**data.get('variables', {}), 'nombre': destinatario.nombre}
                mensaje      = plantilla.renderizar(variables)

                notif = Notificacion.objects.create(
                    destinatario = destinatario,
                    plantilla    = plantilla,
                    canal        = data['canal'],
                    asunto       = plantilla.asunto,
                    mensaje      = mensaje,
                )
                procesar_envio(notif)
                resultados.append({
                    'destinatario': destinatario.nombre,
                    'estado':       notif.estado,
                })
            except Destinatario.DoesNotExist:
                resultados.append({'destinatario_id': dest_id, 'estado': 'no_encontrado'})

        enviados = sum(1 for r in resultados if r.get('estado') == 'enviado')
        return Response({
            'ok':        True,
            'total':     len(resultados),
            'enviados':  enviados,
            'fallidos':  len(resultados) - enviados,
            'detalle':   resultados,
        })

@extend_schema(tags=['Stats'])
@api_view(['GET'])
def stats(request):
    total     = Notificacion.objects.count()
    enviados  = Notificacion.objects.filter(estado='enviado').count()
    fallidos  = Notificacion.objects.filter(estado='fallido').count()
    pendientes= Notificacion.objects.filter(estado='pendiente').count()
    por_canal = {
        'email':    Notificacion.objects.filter(canal='email').count(),
        'whatsapp': Notificacion.objects.filter(canal='whatsapp').count(),
    }
    return Response({
        'ok': True,
        'data': {
            'total':      total,
            'enviados':   enviados,
            'fallidos':   fallidos,
            'pendientes': pendientes,
            'tasa_exito': f'{round(enviados/total*100, 1)}%' if total else '0%',
            'por_canal':  por_canal,
        }
    })