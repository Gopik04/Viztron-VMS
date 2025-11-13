# Django Channels ASGI application
from .asgi import application

# Celery
from .celery import app as celery_app

__all__ = ['celery_app']
