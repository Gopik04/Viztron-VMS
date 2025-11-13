"""
Admin configuration for devices.
"""
from django.contrib import admin
from .models import Device, DeviceHealthLog


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'device_type', 'location', 'status', 'last_heartbeat', 'registered_at']
    list_filter = ['device_type', 'status', 'registered_at']
    search_fields = ['id', 'name', 'location']
    readonly_fields = ['registered_at', 'updated_at']


@admin.register(DeviceHealthLog)
class DeviceHealthLogAdmin(admin.ModelAdmin):
    list_display = ['device', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'

