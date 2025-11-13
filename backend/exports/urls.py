"""
URLs for exports app.
"""
from django.urls import path
from .views import export_visits_csv, export_visits_xlsx, export_visits_pdf

urlpatterns = [
    path('visits/csv/', export_visits_csv, name='export-visits-csv'),
    path('visits/xlsx/', export_visits_xlsx, name='export-visits-xlsx'),
    path('visits/pdf/', export_visits_pdf, name='export-visits-pdf'),
]

