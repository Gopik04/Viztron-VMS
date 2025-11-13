"""
Serializers for devices app.
"""
from rest_framework import serializers
from .models import Device, DeviceHealthLog


class DeviceSerializer(serializers.ModelSerializer):
    """Device serializer."""
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    device_type_display = serializers.CharField(source='get_device_type_display', read_only=True)
    is_online = serializers.SerializerMethodField()
    
    class Meta:
        model = Device
        fields = ['id', 'name', 'device_type', 'device_type_display', 'location',
                  'status', 'status_display', 'capabilities', 'last_heartbeat',
                  'last_online', 'version', 'registered_by', 'registered_at',
                  'updated_at', 'is_online']
        read_only_fields = ['registered_by', 'registered_at', 'updated_at']
    
    def get_is_online(self, obj):
        return obj.status == 'online'


class DeviceHealthLogSerializer(serializers.ModelSerializer):
    """Device health log serializer."""
    device = DeviceSerializer(read_only=True)
    
    class Meta:
        model = DeviceHealthLog
        fields = ['id', 'device', 'status', 'message', 'metrics', 'created_at']
        read_only_fields = ['id', 'created_at']

