from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    # Connection URL: ws://127.0.0.1:8000/ws/match/<match_id>/
    re_path(r'ws/match/(?P<match_id>\d+)/$', consumers.MatchConsumer.as_asgi()),
]