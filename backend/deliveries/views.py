"""
Views for deliveries app.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import Delivery
from .serializers import DeliverySerializer
from accounts.models import AuditLog
from accounts.permissions import IsAdminOrReceptionist


class DeliveryViewSet(viewsets.ModelViewSet):
    """Delivery management viewset."""
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        return queryset
    
    @action(detail=True, methods=['post'], url_path='arrive')
    def arrive(self, request, pk=None):
        """Mark delivery as arrived."""
        delivery = self.get_object()
        delivery.mark_arrived(user=request.user)
        
        AuditLog.objects.create(
            user=request.user,
            action='update',
            model_name='Delivery',
            object_id=str(delivery.id),
            description=f"Marked delivery {delivery.company_name} as arrived",
            ip_address=self.get_client_ip(request),
        )
        
        return Response(DeliverySerializer(delivery).data)
    
    @action(detail=True, methods=['post'], url_path='complete')
    def complete(self, request, pk=None):
        """Mark delivery as completed."""
        delivery = self.get_object()
        delivery.mark_completed()
        
        AuditLog.objects.create(
            user=request.user,
            action='update',
            model_name='Delivery',
            object_id=str(delivery.id),
            description=f"Completed delivery {delivery.company_name}",
            ip_address=self.get_client_ip(request),
        )
        
        return Response(DeliverySerializer(delivery).data)
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

