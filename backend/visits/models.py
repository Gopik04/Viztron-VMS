"""
Visit and Visitor models.
"""
from django.db import models
from django.utils import timezone
from django.conf import settings
from accounts.models import User, encrypt_pii, decrypt_pii
import uuid
import qrcode
from io import BytesIO
from django.core.files.base import ContentFile


class Visitor(models.Model):
    """Visitor profile."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    # Encrypted PII
    id_number_encrypted = models.TextField(blank=True)  # Encrypted ID number
    vehicle_number_encrypted = models.TextField(blank=True)  # Encrypted vehicle number
    photo = models.ImageField(upload_to='visitor_photos/', blank=True, null=True)
    special_requirements = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'visitors'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def set_id_number(self, id_number: str):
        """Encrypt and store ID number."""
        if id_number:
            self.id_number_encrypted = encrypt_pii(id_number)
    
    def get_id_number(self) -> str:
        """Decrypt and return ID number."""
        if self.id_number_encrypted:
            try:
                return decrypt_pii(self.id_number_encrypted)
            except:
                return ''
        return ''
    
    def set_vehicle_number(self, vehicle_number: str):
        """Encrypt and store vehicle number."""
        if vehicle_number:
            self.vehicle_number_encrypted = encrypt_pii(vehicle_number)
    
    def get_vehicle_number(self) -> str:
        """Decrypt and return vehicle number."""
        if self.vehicle_number_encrypted:
            try:
                return decrypt_pii(self.vehicle_number_encrypted)
            except:
                return ''
        return ''


class Visit(models.Model):
    """Visit record."""
    VISIT_TYPE_CHOICES = [
        ('walkin', 'Walk-in'),
        ('preregistered', 'Pre-registered'),
        ('delivery', 'Delivery/Vendor'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('checked_in', 'Checked In'),
        ('checked_out', 'Checked Out'),
        ('cancelled', 'Cancelled'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    visitor = models.ForeignKey(Visitor, on_delete=models.CASCADE, related_name='visits')
    host = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='hosted_visits')
    visit_type = models.CharField(max_length=20, choices=VISIT_TYPE_CHOICES, default='walkin')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    purpose = models.TextField()
    expected_arrival = models.DateTimeField(null=True, blank=True)
    check_in_time = models.DateTimeField(null=True, blank=True)
    check_out_time = models.DateTimeField(null=True, blank=True)
    checked_in_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                                     related_name='checked_in_visits', blank=True)
    checked_out_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,
                                      related_name='checked_out_visits', blank=True)
    rejection_reason = models.TextField(blank=True)
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)
    qr_token = models.CharField(max_length=100, unique=True, blank=True)
    visitor_card_issued = models.BooleanField(default=False)
    visitor_card_number = models.CharField(max_length=50, blank=True)
    visitor_card_returned = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'visits'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['status', '-created_at']),
            models.Index(fields=['host', '-created_at']),
            models.Index(fields=['qr_token']),
        ]
    
    def __str__(self):
        return f"{self.visitor} - {self.get_status_display()}"
    
    def generate_qr_code(self):
        """Generate QR code for visit."""
        if not self.qr_token:
            self.qr_token = str(uuid.uuid4())
            self.save()
        
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(self.qr_token)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        filename = f'qr_{self.id}.png'
        self.qr_code.save(filename, ContentFile(buffer.read()), save=False)
        self.save()
    
    def check_in(self, user):
        """Check in visitor."""
        self.status = 'checked_in'
        self.check_in_time = timezone.now()
        self.checked_in_by = user
        self.save()
    
    def check_out(self, user):
        """Check out visitor."""
        self.status = 'checked_out'
        self.check_out_time = timezone.now()
        self.checked_out_by = user
        self.visitor_card_returned = True
        self.save()


class VisitApproval(models.Model):
    """Approval record for visits."""
    APPROVAL_TYPE_CHOICES = [
        ('host', 'Host Approval'),
        ('receptionist', 'Receptionist Approval'),
    ]
    
    visit = models.ForeignKey(Visit, on_delete=models.CASCADE, related_name='approvals')
    approver = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    approval_type = models.CharField(max_length=20, choices=APPROVAL_TYPE_CHOICES)
    approved = models.BooleanField(default=False)
    reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'visit_approvals'
        ordering = ['-created_at']
    
    def __str__(self):
        status = 'Approved' if self.approved else 'Rejected'
        return f"{self.visit} - {status} by {self.approver}"

