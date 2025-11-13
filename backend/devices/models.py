"""
Device registration and health models.
"""
from django.db import models
from django.utils import timezone
from django.conf import settings


class Device(models.Model):
    """Registered kiosk device."""
    DEVICE_TYPE_CHOICES = [
        ('kiosk', 'Kiosk'),
        ('reception', 'Reception Terminal'),
        ('mobile', 'Mobile App'),
    ]
    
    STATUS_CHOICES = [
        ('online', 'Online'),
        ('offline', 'Offline'),
        ('maintenance', 'Maintenance'),
    ]
    
    id = models.CharField(primary_key=True, max_length=100)  # device_id
    name = models.CharField(max_length=100)
    device_type = models.CharField(max_length=20, choices=DEVICE_TYPE_CHOICES, default='kiosk')
    location = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='offline')
    capabilities = models.JSONField(default=dict)  # e.g., {"camera": true, "printer": false}
    last_heartbeat = models.DateTimeField(null=True, blank=True)
    last_online = models.DateTimeField(null=True, blank=True)
    version = models.CharField(max_length=50, blank=True)
    registered_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True)
    registered_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'devices'
        ordering = ['-last_heartbeat']
    
    def __str__(self):
        return f"{self.name} ({self.id})"
    
    def update_heartbeat(self):
        """Update device heartbeat."""
        self.last_heartbeat = timezone.now()
        self.last_online = timezone.now()
        if self.status == 'offline':
            self.status = 'online'
        self.save()
    
    def check_offline(self):
        """Check if device should be marked offline."""
        if self.last_heartbeat:
            delta = timezone.now() - self.last_heartbeat
            if delta.total_seconds() > settings.DEVICE_OFFLINE_THRESHOLD:
                self.status = 'offline'
                self.save()


class DeviceHealthLog(models.Model):
    """Device health log entries."""
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='health_logs')
    status = models.CharField(max_length=20)
    message = models.TextField(blank=True)
    metrics = models.JSONField(default=dict)  # CPU, memory, disk, etc.
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'device_health_logs'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['device', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.device} - {self.status} at {self.created_at}"

