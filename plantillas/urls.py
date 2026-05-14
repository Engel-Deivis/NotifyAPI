from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PlantillaViewSet

router = DefaultRouter()
router.register('', PlantillaViewSet, basename='plantilla')
urlpatterns = [path('', include(router.urls))]