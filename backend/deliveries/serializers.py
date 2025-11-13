"""
Serializers for deliveries app.
"""
from rest_framework import serializers
from .models import Delivery
from accounts.serializers import UserSerializer


class DeliverySerializer(serializers.ModelSerializer):
    """Delivery serializer."""
    received_by = UserSerializer(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Delivery
        fields = ['id', 'company_name', 'delivery_person_name', 'phone',
                  'items_description', 'expected_arrival', 'arrival_time',
                  'completion_time', 'status', 'status_display', 'received_by',
                  'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'arrival_time', 'completion_time', 'received_by',
                           'created_at', 'updated_at']

