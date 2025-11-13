"""
WebSocket consumers for real-time updates.
"""
import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from .models import Visit

User = get_user_model()


class VisitConsumer(AsyncWebsocketConsumer):
    """Consumer for individual visit updates."""
    
    async def connect(self):
        self.visit_id = self.scope['url_route']['kwargs']['visit_id']
        self.room_group_name = f'visit_{self.visit_id}'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message_type = text_data_json.get('type')
        
        if message_type == 'approve':
            await self.handle_approve(text_data_json)
        elif message_type == 'reject':
            await self.handle_reject(text_data_json)
    
    async def visit_update(self, event):
        """Send visit update to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'visit_update',
            'data': event['data']
        }))
    
    @database_sync_to_async
    def handle_approve(self, data):
        """Handle approval."""
        # This would trigger approval logic
        pass
    
    @database_sync_to_async
    def handle_reject(self, data):
        """Handle rejection."""
        # This would trigger rejection logic
        pass


class HostConsumer(AsyncWebsocketConsumer):
    """Consumer for host notifications."""
    
    async def connect(self):
        self.user_id = self.scope['url_route']['kwargs']['user_id']
        self.room_group_name = f'host_{self.user_id}'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def host_notification(self, event):
        """Send notification to host."""
        await self.send(text_data=json.dumps({
            'type': 'notification',
            'data': event['data']
        }))


class ReceptionistConsumer(AsyncWebsocketConsumer):
    """Consumer for receptionist queue updates."""
    
    async def connect(self):
        self.room_group_name = 'receptionist_queue'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def queue_update(self, event):
        """Send queue update to receptionist."""
        await self.send(text_data=json.dumps({
            'type': 'queue_update',
            'data': event['data']
        }))

