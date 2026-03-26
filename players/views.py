
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Player
from .serializers import PlayerSerializer
from django.shortcuts import get_object_or_404

class PlayerListView(APIView):
    def get(self, request):
        players = Player.objects.all().order_by('-goals')
        serializer = PlayerSerializer(players, many=True)
        return Response(serializer.data)

class PlayerDetailView(APIView):
    def get(self, request, pk):
        player = get_object_or_404(Player, pk=pk)
        serializer = PlayerSerializer(player)
        return Response(serializer.data)