"""
URLs for visits app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VisitorViewSet, VisitViewSet

router = DefaultRouter()
router.register(r'visitors', VisitorViewSet, basename='visitor')
router.register(r'', VisitViewSet, basename='visit')

urlpatterns = [
    path('', include(router.urls)),
]

