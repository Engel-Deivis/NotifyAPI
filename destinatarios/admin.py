from django.contrib import admin
from .models import Destinatario

@admin.register(Destinatario)
class DestinatarioAdmin(admin.ModelAdmin):
    list_display  = ['nombre', 'email', 'telefono', 'empresa', 'activo', 'creado']
    list_filter   = ['activo']
    search_fields = ['nombre', 'email', 'empresa']
    list_editable = ['activo']