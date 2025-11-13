"""
Serializers for templates app.
"""
from rest_framework import serializers
from .models import MailTemplate, SMSTemplate


class MailTemplateSerializer(serializers.ModelSerializer):
    """Mail template serializer."""
    template_type_display = serializers.CharField(source='get_template_type_display', read_only=True)
    
    class Meta:
        model = MailTemplate
        fields = ['id', 'name', 'template_type', 'template_type_display', 'subject',
                  'body', 'placeholders', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class SMSTemplateSerializer(serializers.ModelSerializer):
    """SMS template serializer."""
    template_type_display = serializers.CharField(source='get_template_type_display', read_only=True)
    
    class Meta:
        model = SMSTemplate
        fields = ['id', 'name', 'template_type', 'template_type_display', 'message',
                  'placeholders', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

