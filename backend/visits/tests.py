"""
Tests for visits app.
"""
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from .models import Visitor, Visit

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


@pytest.fixture
def host_user(db):
    return User.objects.create_user(
        username='host',
        email='host@test.com',
        password='testpass123',
        role='host'
    )


@pytest.fixture
def receptionist_user(db):
    return User.objects.create_user(
        username='receptionist',
        email='receptionist@test.com',
        password='testpass123',
        role='receptionist'
    )


@pytest.fixture
def visitor(db):
    return Visitor.objects.create(
        first_name='John',
        last_name='Doe',
        email='john@example.com',
        phone='1234567890'
    )


@pytest.mark.django_db
def test_create_visitor(api_client, admin_user):
    """Test creating a visitor."""
    api_client.force_authenticate(user=admin_user)
    response = api_client.post('/api/visits/visitors/', {
        'first_name': 'Jane',
        'last_name': 'Smith',
        'email': 'jane@example.com',
        'phone': '9876543210',
    })
    assert response.status_code == status.HTTP_201_CREATED
    assert Visitor.objects.filter(first_name='Jane').exists()


@pytest.mark.django_db
def test_create_visit(api_client, host_user):
    """Test creating a visit."""
    api_client.force_authenticate(user=host_user)
    response = api_client.post('/api/visits/pre-register/', {
        'visitor_data': {
            'first_name': 'Test',
            'last_name': 'Visitor',
            'email': 'test@example.com',
        },
        'purpose': 'Meeting',
        'host': host_user.id,
    }, format='json')
    assert response.status_code == status.HTTP_201_CREATED
    assert Visit.objects.filter(purpose='Meeting').exists()


@pytest.mark.django_db
def test_approve_visit(api_client, host_user, visitor):
    """Test approving a visit."""
    visit = Visit.objects.create(
        visitor=visitor,
        host=host_user,
        purpose='Test purpose',
        status='pending'
    )
    api_client.force_authenticate(user=host_user)
    response = api_client.post(f'/api/visits/{visit.id}/approve/')
    assert response.status_code == status.HTTP_200_OK
    visit.refresh_from_db()
    assert visit.status == 'approved'


@pytest.mark.django_db
def test_checkin_visit(api_client, receptionist_user, visitor):
    """Test checking in a visit."""
    visit = Visit.objects.create(
        visitor=visitor,
        purpose='Test purpose',
        status='approved'
    )
    api_client.force_authenticate(user=receptionist_user)
    response = api_client.post(f'/api/visits/{visit.id}/checkin/')
    assert response.status_code == status.HTTP_200_OK
    visit.refresh_from_db()
    assert visit.status == 'checked_in'
    assert visit.check_in_time is not None


@pytest.mark.django_db
def test_checkout_visit(api_client, receptionist_user, visitor):
    """Test checking out a visit."""
    visit = Visit.objects.create(
        visitor=visitor,
        purpose='Test purpose',
        status='checked_in'
    )
    api_client.force_authenticate(user=receptionist_user)
    response = api_client.post(f'/api/visits/{visit.id}/checkout/')
    assert response.status_code == status.HTTP_200_OK
    visit.refresh_from_db()
    assert visit.status == 'checked_out'
    assert visit.check_out_time is not None


@pytest.mark.django_db
def test_verify_qr_token(api_client, visitor):
    """Test verifying QR token."""
    visit = Visit.objects.create(
        visitor=visitor,
        purpose='Test purpose',
        qr_token='test-token-123'
    )
    response = api_client.post(f'/api/visits/{visit.id}/verify-token/', {
        'token': 'test-token-123'
    }, format='json')
    assert response.status_code == status.HTTP_200_OK
    assert response.data['valid'] is True

