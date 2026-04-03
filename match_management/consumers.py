import json
from channels.generic.websocket import AsyncWebsocketConsumer

class MatchConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.match_id = self.scope['url_route']['kwargs']['match_id']
        self.room_group_name = f'match_{self.match_id}'

        # Join the match group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        # Leave the match group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # This method is triggered by the 'match_update' type in models.py
    async def match_update(self, event):
        # Send data to the React Frontend
        await self.send(text_data=json.dumps(event['data']))