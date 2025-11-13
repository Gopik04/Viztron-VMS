"""
WebSocket routing for visits app.
"""
from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/visits/(?P<visit_id>[0-9a-f-]+)/$', consumers.VisitConsumer.as_asgi()),
    re_path(r'ws/host/(?P<user_id>\d+)/$', consumers.HostConsumer.as_asgi()),
    re_path(r'ws/receptionist/$', consumers.ReceptionistConsumer.as_asgi()),
]

