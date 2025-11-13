"""
Mail and SMS template models.
"""
from django.db import models
from ckeditor.fields import RichTextField


class MailTemplate(models.Model):
    """Email template."""
    TEMPLATE_TYPE_CHOICES = [
        ('invitation', 'Invitation'),
        ('approval', 'Approval'),
        ('rejection', 'Rejection'),
        ('reminder', 'Reminder'),
        ('checkin', 'Check-in Confirmation'),
        ('checkout', 'Check-out Confirmation'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    template_type = models.CharField(max_length=20, choices=TEMPLATE_TYPE_CHOICES)
    subject = models.CharField(max_length=200)
    body = RichTextField()
    placeholders = models.JSONField(default=list)  # Available placeholders
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'mail_templates'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class SMSTemplate(models.Model):
    """SMS template."""
    TEMPLATE_TYPE_CHOICES = [
        ('invitation', 'Invitation'),
        ('approval', 'Approval'),
        ('rejection', 'Rejection'),
        ('reminder', 'Reminder'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    template_type = models.CharField(max_length=20, choices=TEMPLATE_TYPE_CHOICES)
    message = models.TextField(max_length=160)
    placeholders = models.JSONField(default=list)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'sms_templates'
        ordering = ['name']
    
    def __str__(self):
        return self.name

