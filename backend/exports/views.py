"""
Export views for CSV/XLSX/PDF.
"""
from rest_framework import views, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.http import HttpResponse
from django.db.models import Q
from datetime import datetime, timedelta
import csv
import openpyxl
from openpyxl.styles import Font, Alignment
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from visits.models import Visit
from accounts.permissions import IsAdminOrAuditor


@api_view(['GET'])
@permission_classes([IsAdminOrAuditor])
def export_visits_csv(request):
    """Export visits as CSV."""
    start_date = request.query_params.get('start_date')
    end_date = request.query_params.get('end_date')
    status_filter = request.query_params.get('status')
    
    queryset = Visit.objects.select_related('visitor', 'host').all()
    
    if start_date:
        queryset = queryset.filter(created_at__date__gte=start_date)
    if end_date:
        queryset = queryset.filter(created_at__date__lte=end_date)
    if status_filter:
        queryset = queryset.filter(status=status_filter)
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="visits_{datetime.now().strftime("%Y%m%d")}.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Visitor Name', 'Email', 'Host', 'Visit Type', 'Status',
                     'Purpose', 'Check-in', 'Check-out', 'Created'])
    
    for visit in queryset:
        writer.writerow([
            f"{visit.visitor.first_name} {visit.visitor.last_name}",
            visit.visitor.email,
            visit.host.get_full_name() if visit.host else '',
            visit.get_visit_type_display(),
            visit.get_status_display(),
            visit.purpose,
            visit.check_in_time.strftime('%Y-%m-%d %H:%M') if visit.check_in_time else '',
            visit.check_out_time.strftime('%Y-%m-%d %H:%M') if visit.check_out_time else '',
            visit.created_at.strftime('%Y-%m-%d %H:%M'),
        ])
    
    return response


@api_view(['GET'])
@permission_classes([IsAdminOrAuditor])
def export_visits_xlsx(request):
    """Export visits as XLSX."""
    start_date = request.query_params.get('start_date')
    end_date = request.query_params.get('end_date')
    status_filter = request.query_params.get('status')
    
    queryset = Visit.objects.select_related('visitor', 'host').all()
    
    if start_date:
        queryset = queryset.filter(created_at__date__gte=start_date)
    if end_date:
        queryset = queryset.filter(created_at__date__lte=end_date)
    if status_filter:
        queryset = queryset.filter(status=status_filter)
    
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'Visits'
    
    # Headers
    headers = ['Visitor Name', 'Email', 'Host', 'Visit Type', 'Status',
               'Purpose', 'Check-in', 'Check-out', 'Created']
    ws.append(headers)
    
    # Style headers
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal='center')
    
    # Data
    for visit in queryset:
        ws.append([
            f"{visit.visitor.first_name} {visit.visitor.last_name}",
            visit.visitor.email,
            visit.host.get_full_name() if visit.host else '',
            visit.get_visit_type_display(),
            visit.get_status_display(),
            visit.purpose,
            visit.check_in_time.strftime('%Y-%m-%d %H:%M') if visit.check_in_time else '',
            visit.check_out_time.strftime('%Y-%m-%d %H:%M') if visit.check_out_time else '',
            visit.created_at.strftime('%Y-%m-%d %H:%M'),
        ])
    
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename="visits_{datetime.now().strftime("%Y%m%d")}.xlsx"'
    wb.save(response)
    return response


@api_view(['GET'])
@permission_classes([IsAdminOrAuditor])
def export_visits_pdf(request):
    """Export visits as PDF."""
    start_date = request.query_params.get('start_date')
    end_date = request.query_params.get('end_date')
    status_filter = request.query_params.get('status')
    
    queryset = Visit.objects.select_related('visitor', 'host').all()
    
    if start_date:
        queryset = queryset.filter(created_at__date__gte=start_date)
    if end_date:
        queryset = queryset.filter(created_at__date__lte=end_date)
    if status_filter:
        queryset = queryset.filter(status=status_filter)
    
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="visits_{datetime.now().strftime("%Y%m%d")}.pdf"'
    
    doc = SimpleDocTemplate(response, pagesize=letter)
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    elements.append(Paragraph('Visit Report', styles['Title']))
    elements.append(Spacer(1, 12))
    
    # Table data
    data = [['Visitor', 'Host', 'Type', 'Status', 'Check-in', 'Check-out']]
    
    for visit in queryset[:100]:  # Limit for PDF
        data.append([
            f"{visit.visitor.first_name} {visit.visitor.last_name}",
            visit.host.get_full_name() if visit.host else '',
            visit.get_visit_type_display(),
            visit.get_status_display(),
            visit.check_in_time.strftime('%Y-%m-%d %H:%M') if visit.check_in_time else '',
            visit.check_out_time.strftime('%Y-%m-%d %H:%M') if visit.check_out_time else '',
        ])
    
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    elements.append(table)
    doc.build(elements)
    return response

