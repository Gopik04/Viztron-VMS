"""
Views for visits app.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.db import models
from .models import Visitor, Visit, VisitApproval
from .serializers import VisitorSerializer, VisitSerializer, VisitCreateSerializer, VisitApprovalSerializer
from accounts.models import AuditLog
from accounts.permissions import IsAdminOrReceptionist, IsAdminOrHost, IsReceptionist


class VisitorViewSet(viewsets.ModelViewSet):
    """Visitor management viewset."""
    queryset = Visitor.objects.all()
    serializer_class = VisitorSerializer
    permission_classes = [IsAuthenticated]
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        # Show PII only to authorized users
        context['show_pii'] = (self.request.user.is_admin or 
                              self.request.user.is_receptionist)
        return context
    
    @action(detail=False, methods=['get'], url_path='search')
    def search(self, request):
        """Search visitors by ID number or name."""
        query = request.query_params.get('q', '')
        if not query:
            return Response({'results': []})
        
        visitors = Visitor.objects.filter(
            models.Q(first_name__icontains=query) |
            models.Q(last_name__icontains=query) |
            models.Q(email__icontains=query) |
            models.Q(phone__icontains=query)
        )[:10]
        
        serializer = self.get_serializer(visitors, many=True)
        return Response({'results': serializer.data})


class VisitViewSet(viewsets.ModelViewSet):
    """Visit management viewset."""
    queryset = Visit.objects.select_related('visitor', 'host').all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return VisitCreateSerializer
        return VisitSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user
        
        # Allow anonymous access for specific public actions (e.g., verify-token)
        if hasattr(user, 'is_authenticated') and user.is_authenticated:
            # Filter by role
            if getattr(user, 'is_host', False):
                queryset = queryset.filter(host=user)
            elif getattr(user, 'is_receptionist', False):
                # Receptionists see all visits
                pass
            elif not getattr(user, 'is_admin', False):
                queryset = queryset.none()
        
        # Filter by status
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        return queryset
    
    @action(detail=False, methods=['post'], url_path='pre-register')
    def pre_register(self, request):
        """Pre-register a visitor."""
        serializer = VisitCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        visit = serializer.save(host=request.user, visit_type='preregistered')
        
        AuditLog.objects.create(
            user=request.user,
            action='create',
            model_name='Visit',
            object_id=str(visit.id),
            description=f"Pre-registered visit for {visit.visitor}",
            ip_address=self.get_client_ip(request),
        )
        
        return Response(VisitSerializer(visit, context={'request': request}).data,
                       status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'], url_path='verify-token', permission_classes=[AllowAny])
    def verify_token(self, request, pk=None):
        """Verify QR token for check-in."""
        visit = self.get_object()
        token = request.data.get('token')
        
        if visit.qr_token == token:
            return Response({
                'valid': True,
                'visit': VisitSerializer(visit, context={'request': request}).data
            })
        return Response({'valid': False}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], url_path='checkin')
    def checkin(self, request, pk=None):
        """Check in visitor."""
        visit = self.get_object()
        permission_classes = [IsAdminOrReceptionist]
        
        if visit.status == 'approved' or visit.status == 'pending':
            visit.check_in(request.user)
            
            AuditLog.objects.create(
                user=request.user,
                action='checkin',
                model_name='Visit',
                object_id=str(visit.id),
                description=f"Checked in {visit.visitor}",
                ip_address=self.get_client_ip(request),
            )
            
            return Response(VisitSerializer(visit, context={'request': request}).data)
        return Response({'error': 'Visit must be approved to check in'},
                       status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], url_path='checkout')
    def checkout(self, request, pk=None):
        """Check out visitor."""
        visit = self.get_object()
        permission_classes = [IsAdminOrReceptionist]
        
        if visit.status == 'checked_in':
            visit.check_out(request.user)
            
            AuditLog.objects.create(
                user=request.user,
                action='checkout',
                model_name='Visit',
                object_id=str(visit.id),
                description=f"Checked out {visit.visitor}",
                ip_address=self.get_client_ip(request),
            )
            
            return Response(VisitSerializer(visit, context={'request': request}).data)
        return Response({'error': 'Visit must be checked in to check out'},
                       status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], url_path='approve')
    def approve(self, request, pk=None):
        """Approve visit (host or receptionist)."""
        visit = self.get_object()
        user = request.user
        
        if user.is_host and visit.host != user:
            return Response({'error': 'Not authorized'}, status=status.HTTP_403_FORBIDDEN)
        
        approval_type = 'host' if user.is_host else 'receptionist'
        VisitApproval.objects.create(
            visit=visit,
            approver=user,
            approval_type=approval_type,
            approved=True,
        )
        
        # Auto-approve if host approved (receptionist can still override)
        if user.is_host:
            visit.status = 'approved'
            visit.save()
        
        AuditLog.objects.create(
            user=user,
            action='approve',
            model_name='Visit',
            object_id=str(visit.id),
            description=f"Approved visit for {visit.visitor}",
            ip_address=self.get_client_ip(request),
        )
        
        return Response(VisitSerializer(visit, context={'request': request}).data)
    
    @action(detail=True, methods=['post'], url_path='reject')
    def reject(self, request, pk=None):
        """Reject visit."""
        visit = self.get_object()
        user = request.user
        reason = request.data.get('reason', '')
        
        if user.is_host and visit.host != user:
            return Response({'error': 'Not authorized'}, status=status.HTTP_403_FORBIDDEN)
        
        approval_type = 'host' if user.is_host else 'receptionist'
        VisitApproval.objects.create(
            visit=visit,
            approver=user,
            approval_type=approval_type,
            approved=False,
            reason=reason,
        )
        
        visit.status = 'rejected'
        visit.rejection_reason = reason
        visit.save()
        
        AuditLog.objects.create(
            user=user,
            action='reject',
            model_name='Visit',
            object_id=str(visit.id),
            description=f"Rejected visit for {visit.visitor}: {reason}",
            ip_address=self.get_client_ip(request),
        )
        
        return Response(VisitSerializer(visit, context={'request': request}).data)
    
    @action(detail=False, methods=['get'], url_path='queue')
    def queue(self, request):
        """Get pending visits queue for receptionist."""
        permission_classes = [IsAdminOrReceptionist]
        queryset = self.get_queryset().filter(status__in=['pending', 'approved'])
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

