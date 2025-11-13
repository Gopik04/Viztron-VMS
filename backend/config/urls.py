"""
URL configuration for VMS project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse
from rest_framework.documentation import include_docs_urls
from rest_framework.schemas import get_schema_view
from rest_framework.permissions import AllowAny

schema_view = get_schema_view(
    title='VMS API',
    version='1.0.0',
    permission_classes=[AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/visits/', include('visits.urls')),
    path('api/devices/', include('devices.urls')),
    path('api/deliveries/', include('deliveries.urls')),
    path('api/reports/', include('reports.urls')),
    path('api/templates/', include('templates.urls')),
    path('api/exports/', include('exports.urls')),
    path('api/docs/', include_docs_urls(title='VMS API')),
    path('api/schema/', schema_view, name='openapi-schema'),
    path('health/', lambda request: HttpResponse('OK'), name='health'),
    path('ckeditor/', include('ckeditor_uploader.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

