"""
Custom permissions for VMS.
"""
from rest_framework import permissions


class IsAdmin(permissions.BasePermission):
    """Only admin users."""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin


class IsHost(permissions.BasePermission):
    """Only host users."""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_host


class IsReceptionist(permissions.BasePermission):
    """Only receptionist users."""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_receptionist


class IsAdminOrReceptionist(permissions.BasePermission):
    """Admin or receptionist."""
    def has_permission(self, request, view):
        return (request.user and request.user.is_authenticated and 
                (request.user.is_admin or request.user.is_receptionist))


class IsAdminOrSupport(permissions.BasePermission):
    """Admin or support."""
    def has_permission(self, request, view):
        return (request.user and request.user.is_authenticated and 
                (request.user.is_admin or request.user.role == 'support'))


class IsAdminOrHost(permissions.BasePermission):
    """Admin or host."""
    def has_permission(self, request, view):
        return (request.user and request.user.is_authenticated and 
                (request.user.is_admin or request.user.is_host))


class IsAdminOrAuditor(permissions.BasePermission):
    """Admin or auditor."""
    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and (request.user.is_admin or getattr(request.user, 'role', '') == 'auditor')
        )
