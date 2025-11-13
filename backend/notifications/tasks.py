"""
Celery tasks for notifications.
"""
from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from visits.models import Visit
from templates.models import MailTemplate, SMSTemplate


@shared_task
def send_visit_invitation(visit_id):
    """Send visit invitation email."""
    try:
        visit = Visit.objects.get(id=visit_id)
        template = MailTemplate.objects.filter(
            template_type='invitation',
            is_active=True
        ).first()
        
        if template and visit.visitor.email:
            # Replace placeholders
            subject = template.subject.replace('{{visitor_name}}', visit.visitor.first_name)
            body = template.body.replace('{{visitor_name}}', visit.visitor.first_name)
            body = body.replace('{{host_name}}', visit.host.get_full_name() if visit.host else '')
            body = body.replace('{{purpose}}', visit.purpose)
            
            send_mail(
                subject,
                body,
                settings.DEFAULT_FROM_EMAIL,
                [visit.visitor.email],
                fail_silently=False,
            )
    except Exception as e:
        print(f"Error sending invitation: {e}")


@shared_task
def send_approval_notification(visit_id, approved=True):
    """Send approval/rejection notification."""
    try:
        visit = Visit.objects.get(id=visit_id)
        template_type = 'approval' if approved else 'rejection'
        template = MailTemplate.objects.filter(
            template_type=template_type,
            is_active=True
        ).first()
        
        if template and visit.visitor.email:
            subject = template.subject.replace('{{visitor_name}}', visit.visitor.first_name)
            body = template.body.replace('{{visitor_name}}', visit.visitor.first_name)
            
            send_mail(
                subject,
                body,
                settings.DEFAULT_FROM_EMAIL,
                [visit.visitor.email],
                fail_silently=False,
            )
    except Exception as e:
        print(f"Error sending approval notification: {e}")

