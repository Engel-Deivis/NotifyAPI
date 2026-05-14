from django.db import models

class Destinatario(models.Model):
    nombre   = models.CharField(max_length=200)
    email    = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, help_text='Formato: 18095550000')
    empresa  = models.CharField(max_length=200, blank=True)
    activo   = models.BooleanField(default=True)
    creado   = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Destinatario'
        verbose_name_plural = 'Destinatarios'
        ordering            = ['nombre']

    def __str__(self):
        return f'{self.nombre} ({self.email})'