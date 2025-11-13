"""
Admin configuration for visits.
"""
from django.contrib import admin
from .models import Visitor, Visit, VisitApproval


@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    list_filter = ['created_at']


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ['visitor', 'host', 'visit_type', 'status', 'check_in_time', 'created_at']
    list_filter = ['status', 'visit_type', 'created_at']
    search_fields = ['visitor__first_name', 'visitor__last_name', 'host__username']
    readonly_fields = ['qr_code', 'qr_token', 'check_in_time', 'check_out_time']
    date_hierarchy = 'created_at'


@admin.register(VisitApproval)
class VisitApprovalAdmin(admin.ModelAdmin):
    list_display = ['visit', 'approver', 'approval_type', 'approved', 'created_at']
    list_filter = ['approval_type', 'approved', 'created_at']
    readonly_fields = ['created_at']

