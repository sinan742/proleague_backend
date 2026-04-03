from .serializers import TeamSerializers
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Team
from django.shortcuts import get_object_or_404
from django.db.models import Q  
from matches.models import Match 
from matches.serializers import MatchSerializer 

class TeamApiview(APIView):
    def get(self,request):
        team = Team.objects.all()
        serializers = TeamSerializers(team ,many = True)
        return Response(serializers.data)



class TeamDetailView(APIView):

    def get(self, request, pk):
        team = get_object_or_404(Team, pk=pk)
        team_serializer = TeamSerializers(team)

        all_matches = Match.objects.filter(
            Q(home_team=team) | Q(away_team=team)
        ).order_by('match_date')

        upcoming = all_matches.filter(is_completed=False)
        finished = all_matches.filter(is_completed=True).order_by('-match_date')

        return Response({
            "team_details": team_serializer.data,
            "upcoming": MatchSerializer(upcoming, many=True).data,
            "finished": MatchSerializer(finished, many=True).data
        })