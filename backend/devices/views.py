"""
Views for devices app.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import Device, DeviceHealthLog
from .serializers import DeviceSerializer, DeviceHealthLogSerializer
from accounts.permissions import IsAdminOrSupport
from accounts.models import AuditLog


class DeviceViewSet(viewsets.ModelViewSet):
    """Device management viewset."""
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'id'
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminOrSupport()]
        return [IsAuthenticated()]
    
    def perform_create(self, serializer):
        device = serializer.save(registered_by=self.request.user)
        AuditLog.objects.create(
            user=self.request.user,
            action='create',
            model_name='Device',
            object_id=device.id,
            description=f"Registered device {device.name}",
            ip_address=self.get_client_ip(self.request),
        )
    
    @action(detail=True, methods=['post'], url_path='heartbeat', permission_classes=[IsAuthenticated])
    def heartbeat(self, request, id=None):
        """Update device heartbeat."""
        device = self.get_object()
        device.update_heartbeat()
        
        # Log health metrics if provided
        metrics = request.data.get('metrics', {})
        if metrics:
            DeviceHealthLog.objects.create(
                device=device,
                status=device.status,
                metrics=metrics,
                message=request.data.get('message', ''),
            )
        
        return Response(DeviceSerializer(device).data)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAdminOrSupport])
    def health(self, request):
        """Get all device health status."""
        devices = self.get_queryset()
        for device in devices:
            device.check_offline()
        
        serializer = self.get_serializer(devices, many=True)
        return Response(serializer.data)
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class DeviceHealthLogViewSet(viewsets.ReadOnlyModelViewSet):
    """Device health log viewset."""
    queryset = DeviceHealthLog.objects.select_related('device').all()
    serializer_class = DeviceHealthLogSerializer
    permission_classes = [IsAdminOrSupport]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        device_id = self.request.query_params.get('device_id')
        if device_id:
            queryset = queryset.filter(device_id=device_id)
        return queryset

