"""
URLs for devices app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DeviceViewSet, DeviceHealthLogViewSet

router = DefaultRouter()
router.register(r'', DeviceViewSet, basename='device')
router.register(r'health-logs', DeviceHealthLogViewSet, basename='device-health-log')

urlpatterns = [
    path('', include(router.urls)),
]

