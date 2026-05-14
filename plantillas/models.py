from django.db import models

class Plantilla(models.Model):
    CANALES = [
        ('email',     'Email'),
        ('whatsapp',  'WhatsApp'),
        ('ambos',     'Email y WhatsApp'),
    ]

    nombre      = models.CharField(max_length=200, unique=True)
    canal       = models.CharField(max_length=20, choices=CANALES, default='email')
    asunto      = models.CharField(max_length=300, blank=True, help_text='Solo para email')
    cuerpo      = models.TextField(help_text='Usa {{nombre}}, {{empresa}}, {{mensaje}} como variables')
    activa      = models.BooleanField(default=True)
    creado      = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Plantilla'
        verbose_name_plural = 'Plantillas'
        ordering            = ['nombre']

    def __str__(self):
        return f'{self.nombre} ({self.get_canal_display()})'

    def renderizar(self, variables: dict) -> str:
        texto = self.cuerpo
        for key, value in variables.items():
            texto = texto.replace(f'{{{{{key}}}}}', str(value))
        return texto