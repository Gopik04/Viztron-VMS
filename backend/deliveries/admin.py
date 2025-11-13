"""
Admin configuration for deliveries.
"""
from django.contrib import admin
from .models import Delivery


@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'delivery_person_name', 'status', 'arrival_time', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['company_name', 'delivery_person_name', 'phone']
    date_hierarchy = 'created_at'

