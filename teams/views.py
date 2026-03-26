from .serializers import TeamSerializers
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Team
from django.shortcuts import get_object_or_404

class TeamApiview(APIView):
    def get(self,request):
        team = Team.objects.all()
        serializers = TeamSerializers(team ,many = True)
        return Response(serializers.data)

class TeamDetailView(APIView):
    def get(self, request, pk):
        # This function handles the 404 automatically if the ID doesn't exist
        team = get_object_or_404(Team, pk=pk)
        serializer = TeamSerializers(team)
        return Response(serializer.data)    