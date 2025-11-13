"""
URLs for templates app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MailTemplateViewSet, SMSTemplateViewSet

router = DefaultRouter()
router.register(r'mail', MailTemplateViewSet, basename='mail-template')
router.register(r'sms', SMSTemplateViewSet, basename='sms-template')

urlpatterns = [
    path('', include(router.urls)),
]

