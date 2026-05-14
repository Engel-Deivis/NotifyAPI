from django.contrib import admin
from .models import Plantilla

@admin.register(Plantilla)
class PlantillaAdmin(admin.ModelAdmin):
    list_display  = ['nombre', 'canal', 'activa', 'creado']
    list_filter   = ['canal', 'activa']
    search_fields = ['nombre']
    list_editable = ['activa']