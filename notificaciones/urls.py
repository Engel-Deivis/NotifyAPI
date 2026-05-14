from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NotificacionViewSet, stats

router = DefaultRouter()
router.register('', NotificacionViewSet, basename='notificacion')

urlpatterns = [
    path('', include(router.urls)),
    path('stats/', stats, name='stats'),
]