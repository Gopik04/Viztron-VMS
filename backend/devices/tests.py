"""
Tests for devices app.
"""
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from .models import Device

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def admin_user(db):
    return User.objects.create_user(
        username='admin',
        email='admin@test.com',
        password='testpass123',
        role='admin'
    )


@pytest.mark.django_db
def test_create_device(api_client, admin_user):
    """Test creating a device."""
    api_client.force_authenticate(user=admin_user)
    response = api_client.post('/api/devices/', {
        'id': 'device-001',
        'name': 'Kiosk 1',
        'device_type': 'kiosk',
        'location': 'Main Entrance',
        'capabilities': {'camera': True, 'printer': False},
    }, format='json')
    assert response.status_code == status.HTTP_201_CREATED
    assert Device.objects.filter(id='device-001').exists()


@pytest.mark.django_db
def test_device_heartbeat(api_client, admin_user):
    """Test device heartbeat."""
    device = Device.objects.create(
        id='device-001',
        name='Kiosk 1',
        location='Main Entrance',
        registered_by=admin_user
    )
    api_client.force_authenticate(user=admin_user)
    response = api_client.post(f'/api/devices/{device.id}/heartbeat/', {
        'metrics': {'cpu': 50, 'memory': 60}
    }, format='json')
    assert response.status_code == status.HTTP_200_OK
    device.refresh_from_db()
    assert device.last_heartbeat is not None

