import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
import match_management.routing # Your app's routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proleague_backend.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            match_management.routing.websocket_urlpatterns
        )
    ),
})