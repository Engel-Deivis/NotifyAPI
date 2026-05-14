from django.db import models
from destinatarios.models import Destinatario
from plantillas.models import Plantilla

class Notificacion(models.Model):
    CANALES = [
        ('email',    'Email'),
        ('whatsapp', 'WhatsApp'),
    ]
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('enviado',   'Enviado'),
        ('fallido',   'Fallido'),
    ]

    destinatario = models.ForeignKey(Destinatario, on_delete=models.CASCADE, related_name='notificaciones')
    plantilla    = models.ForeignKey(Plantilla, on_delete=models.SET_NULL, null=True, blank=True, related_name='notificaciones')
    canal        = models.CharField(max_length=20, choices=CANALES)
    asunto       = models.CharField(max_length=300, blank=True)
    mensaje      = models.TextField()
    estado       = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    error        = models.TextField(blank=True)
    enviado_en   = models.DateTimeField(null=True, blank=True)
    creado       = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Notificación'
        verbose_name_plural = 'Notificaciones'
        ordering            = ['-creado']

    def __str__(self):
        return f'{self.get_canal_display()} → {self.destinatario.nombre} [{self.get_estado_display()}]'