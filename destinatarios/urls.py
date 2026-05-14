from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DestinatarioViewSet

router = DefaultRouter()
router.register('', DestinatarioViewSet, basename='destinatario')
urlpatterns = [path('', include(router.urls))]