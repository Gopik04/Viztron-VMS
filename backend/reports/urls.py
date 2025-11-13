"""
URLs for reports app.
"""
from django.urls import path
from .views import dashboard_stats, visits_by_day, top_hosts

urlpatterns = [
    path('dashboard/', dashboard_stats, name='dashboard-stats'),
    path('visits-by-day/', visits_by_day, name='visits-by-day'),
    path('top-hosts/', top_hosts, name='top-hosts'),
]

