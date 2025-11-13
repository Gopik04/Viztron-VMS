"""
Delivery/Vendor tracking models.
"""
from django.db import models
from django.utils import timezone
import uuid
from accounts.models import User


class Delivery(models.Model):
    """Delivery/Vendor visit record."""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('arrived', 'Arrived'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company_name = models.CharField(max_length=200)
    delivery_person_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    items_description = models.TextField()
    expected_arrival = models.DateTimeField(null=True, blank=True)
    arrival_time = models.DateTimeField(null=True, blank=True)
    completion_time = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    received_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name='received_deliveries')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'deliveries'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['status', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.company_name} - {self.delivery_person_name}"
    
    def mark_arrived(self, user=None):
        """Mark delivery as arrived."""
        self.status = 'arrived'
        self.arrival_time = timezone.now()
        if user:
            self.received_by = user
        self.save()
    
    def mark_completed(self):
        """Mark delivery as completed."""
        self.status = 'completed'
        self.completion_time = timezone.now()
        self.save()

