from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Match, MatchPerformance
from .serializers import MatchSerializer, PerformanceSerializer,MatchDetailSerializer
from django.db.models import F, Q, Sum
from teams.models import Team

class MatchListCreateAPIView(APIView):
   
    def get(self, request):
        matches = Match.objects.all().order_by('-match_date')
        serializer = MatchSerializer(matches, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MatchSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MatchDetailAPIView(APIView):
    
    def get(self, request, pk):
        match = get_object_or_404(Match, pk=pk)
        serializer = MatchSerializer(match)
        return Response(serializer.data)

class CompleteMatchAPIView(APIView):
   
    def post(self, request, pk):
        match = get_object_or_404(Match, pk=pk)
        
        if match.is_completed:
            return Response({"error": "This match is already finished."}, status=status.HTTP_400_BAD_REQUEST)

        match.home_score = request.data.get('home_score', match.home_score)
        match.away_score = request.data.get('away_score', match.away_score)
        
        match.is_completed = True
        match.save()

        return Response({
            "message": "Match finalized and player stats updated.",
            "final_score": f"{match.home_score} - {match.away_score}"
        }, status=status.HTTP_200_OK)

class PerformanceCreateAPIView(APIView):
   
    def get(self, request):
        # Optional: Filter by match ID if provided in URL params
        match_id = request.query_params.get('match')
        if match_id:
            stats = MatchPerformance.objects.filter(match_id=match_id)
        else:
            stats = MatchPerformance.objects.all()
            
        serializer = PerformanceSerializer(stats, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = PerformanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class LeagueTableAPIView(APIView):
    def get(self, request):
        teams = Team.objects.all()
        table_data = []

        for team in teams:

            home_m = Match.objects.filter(home_team=team, status='finished')
            away_m = Match.objects.filter(away_team=team, status='finished')

            played = home_m.count() + away_m.count()
            
            wins = (home_m.filter(home_score__gt=F('away_score')).count() +
                    away_m.filter(away_score__gt=F('home_score')).count())
            
            draws = (home_m.filter(home_score=F('away_score')).count() +
                     away_m.filter(away_score=F('home_score')).count())
            
            losses = played - (wins + draws)

            gf = (home_m.aggregate(Sum('home_score'))['home_score__sum'] or 0) + \
                 (away_m.aggregate(Sum('away_score'))['away_score__sum'] or 0)
            
            ga = (home_m.aggregate(Sum('away_score'))['away_score__sum'] or 0) + \
                 (away_m.aggregate(Sum('home_score'))['home_score__sum'] or 0)

            points = (wins * 3) + (draws * 1)

            table_data.append({
                "name": team.name,
                "logo": team.logo if team.logo else None,
                "p": played, "w": wins, "d": draws, "l": losses,
                "gd": gf - ga,
                "pts": points
            })

        # Sort by Points (Primary) and Goal Difference (Secondary)
        table_data = sorted(table_data, key=lambda x: (x['pts'], x['gd']), reverse=True)
        return Response(table_data)


class MatchStatsView(APIView):
   
    def get(self, request, match_id):

        match = get_object_or_404(Match, id=match_id)
        serializer = MatchDetailSerializer(match)
        return Response(serializer.data, status=status.HTTP_200_OK)