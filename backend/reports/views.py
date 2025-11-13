"""
Reporting views.
"""
from rest_framework import views, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Q, Avg
from django.utils import timezone
from datetime import timedelta
from visits.models import Visit
from deliveries.models import Delivery
from accounts.models import User
from accounts.permissions import IsAdmin, IsAdminOrAuditor


@api_view(['GET'])
@permission_classes([IsAdminOrAuditor])
def dashboard_stats(request):
    """Get dashboard statistics."""
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    
    # Visit stats
    total_visits = Visit.objects.count()
    today_visits = Visit.objects.filter(created_at__date=today).count()
    week_visits = Visit.objects.filter(created_at__date__gte=week_ago).count()
    month_visits = Visit.objects.filter(created_at__date__gte=month_ago).count()
    
    # Status breakdown
    status_breakdown = Visit.objects.values('status').annotate(count=Count('id'))
    
    # Top hosts
    top_hosts = User.objects.filter(hosted_visits__isnull=False).annotate(
        visit_count=Count('hosted_visits')
    ).order_by('-visit_count')[:10]
    
    # No-shows (approved but not checked in)
    no_shows = Visit.objects.filter(
        status='approved',
        expected_arrival__lt=timezone.now(),
        check_in_time__isnull=True
    ).count()
    
    # Delivery stats
    total_deliveries = Delivery.objects.count()
    pending_deliveries = Delivery.objects.filter(status='pending').count()
    
    return Response({
        'visits': {
            'total': total_visits,
            'today': today_visits,
            'week': week_visits,
            'month': month_visits,
            'status_breakdown': list(status_breakdown),
            'no_shows': no_shows,
        },
        'deliveries': {
            'total': total_deliveries,
            'pending': pending_deliveries,
        },
        'top_hosts': [
            {'host': host.username, 'visit_count': host.visit_count}
            for host in top_hosts
        ],
    })


@api_view(['GET'])
@permission_classes([IsAdminOrAuditor])
def visits_by_day(request):
    """Get visits grouped by day."""
    days = int(request.query_params.get('days', 30))
    start_date = timezone.now().date() - timedelta(days=days)
    
    visits = Visit.objects.filter(
        created_at__date__gte=start_date
    ).extra(
        select={'day': 'DATE(created_at)'}
    ).values('day').annotate(
        count=Count('id')
    ).order_by('day')
    
    return Response(list(visits))


@api_view(['GET'])
@permission_classes([IsAdminOrAuditor])
def top_hosts(request):
    """Get top hosts by visit count."""
    limit = int(request.query_params.get('limit', 10))
    days = int(request.query_params.get('days', 30))
    start_date = timezone.now() - timedelta(days=days)
    
    hosts = User.objects.filter(
        hosted_visits__created_at__gte=start_date
    ).annotate(
        visit_count=Count('hosted_visits')
    ).order_by('-visit_count')[:limit]
    
    return Response([
        {
            'host_id': host.id,
            'host_name': host.get_full_name() or host.username,
            'visit_count': host.visit_count
        }
        for host in hosts
    ])

