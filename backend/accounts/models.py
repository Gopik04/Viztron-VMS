"""
User and Role models for VMS.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from cryptography.fernet import Fernet
from django.conf import settings
import base64


class User(AbstractUser):
    """Custom User model with roles."""
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('host', 'Host'),
        ('receptionist', 'Receptionist/Security'),
        ('auditor', 'Auditor'),
        ('support', 'Support'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='host')
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    @property
    def is_admin(self):
        return self.role == 'admin' or self.is_superuser
    
    @property
    def is_host(self):
        return self.role == 'host'
    
    @property
    def is_receptionist(self):
        return self.role == 'receptionist'
    
    @property
    def is_auditor(self):
        return self.role == 'auditor'


class AuditLog(models.Model):
    """Audit log for all system actions."""
    ACTION_CHOICES = [
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete'),
        ('login', 'Login'),
        ('logout', 'Logout'),
        ('approve', 'Approve'),
        ('reject', 'Reject'),
        ('checkin', 'Check-in'),
        ('checkout', 'Check-out'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='audit_logs')
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    model_name = models.CharField(max_length=50)
    object_id = models.CharField(max_length=100)
    description = models.TextField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'audit_logs'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['action', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.user} - {self.action} - {self.model_name}"


def encrypt_pii(data: str) -> str:
    """Encrypt PII data."""
    key = base64.urlsafe_b64encode(settings.PII_ENCRYPTION_KEY[:32].ljust(32))
    f = Fernet(key)
    return f.encrypt(data.encode()).decode()


def decrypt_pii(encrypted_data: str) -> str:
    """Decrypt PII data."""
    key = base64.urlsafe_b64encode(settings.PII_ENCRYPTION_KEY[:32].ljust(32))
    f = Fernet(key)
    return f.decrypt(encrypted_data.encode()).decode()

