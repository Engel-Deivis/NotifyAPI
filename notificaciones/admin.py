from django.contrib import admin
from .models import Notificacion

@admin.register(Notificacion)
class NotificacionAdmin(admin.ModelAdmin):
    list_display   = ['destinatario', 'canal', 'asunto', 'estado', 'enviado_en', 'creado']
    list_filter    = ['canal', 'estado']
    search_fields  = ['destinatario__nombre', 'asunto', 'mensaje']
    ordering       = ['-creado']
    readonly_fields = ['estado', 'error', 'enviado_en', 'creado']
    date_hierarchy = 'creado'