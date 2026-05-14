from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path('admin/',              admin.site.urls),
    path('api/notificaciones/', include('notificaciones.urls')),
    path('api/plantillas/',     include('plantillas.urls')),
    path('api/destinatarios/',  include('destinatarios.urls')),
    path('api/schema/',         SpectacularAPIView.as_view(),        name='schema'),
    path('api/docs/',           SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/',          SpectacularRedocView.as_view(url_name='schema'),   name='redoc'),
]

admin.site.site_header  = 'NotifyAPI — Panel Admin'
admin.site.site_title   = 'NotifyAPI'
admin.site.index_title  = 'Sistema de notificaciones · Ángel David'