"""
Views for templates app.
"""
from rest_framework import viewsets
from .models import MailTemplate, SMSTemplate
from .serializers import MailTemplateSerializer, SMSTemplateSerializer
from accounts.permissions import IsAdmin


class MailTemplateViewSet(viewsets.ModelViewSet):
    """Mail template management."""
    queryset = MailTemplate.objects.all()
    serializer_class = MailTemplateSerializer
    permission_classes = [IsAdmin]


class SMSTemplateViewSet(viewsets.ModelViewSet):
    """SMS template management."""
    queryset = SMSTemplate.objects.all()
    serializer_class = SMSTemplateSerializer
    permission_classes = [IsAdmin]

