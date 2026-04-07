from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.shortcuts import get_object_or_404
from matches.models import Match,MatchEvent,MatchStatistics,MatchPerformance
from .serializers import MatchSerializer,MatchEventSerializer,MatchStatisticsSerializer

class AdminMatchListCreateView(APIView):
    """
    GET: List all matches
    POST: Schedule a new match
    """

    def get(self, request):
        matches = Match.objects.all().order_by('-match_date')
        serializer = MatchSerializer(matches, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MatchSerializer(data=request.data)
        if serializer.is_valid():
            # Custom Validation: Prevent a team from playing itself
            home = serializer.validated_data.get('home_team')
            away = serializer.validated_data.get('away_team')
            if home == away:
                return Response(
                    {"error": "A team cannot play against itself."}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdminMatchDetailView(APIView):
    """
    GET: Retrieve a single match
    PUT/PATCH: Update match info (Status, Score, Time)
    DELETE: Remove a fixture
    """
    # permission_classes = [permissions.IsAdminUser]

    def get_object(self, pk):
        try:
            return Match.objects.get(pk=pk)
        except Match.DoesNotExist:
            return None

    def get(self, request, pk):
        match = self.get_object(pk)
        if not match:
            return Response({"error": "Match not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = MatchSerializer(match)
        return Response(serializer.data)

    def put(self, request, pk):
        match = self.get_object(pk)
        # Using partial=True allows the frontend to send only the status or score
        serializer = MatchSerializer(match, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        match = self.get_object(pk)
        if not match:
            return Response(status=status.HTTP_404_NOT_FOUND)
        match.delete()
        return Response({"message": "Match deleted"}, status=status.HTTP_204_NO_CONTENT)

class AdminMatchEventCreateView(APIView):
    # permission_classes = [permissions.IsAdminUser]

    def post(self, request, match_id):
        # Inject match_id into the data before validating
        data = request.data.copy()
        data['match'] = match_id

        
        serializer = MatchEventSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
                
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)    




    
class AdminMatchStatisticsUpdateView(APIView):
    """
    GET: Fetch stats for a specific team in a match.
    PATCH: Update specific fields for that team's stats.
    """
    def get(self, request, match_id, team_id):
        # Fetch the stats row, or create it if it doesn't exist yet
        stats_obj, created = MatchStatistics.objects.get_or_create(
            match_id=match_id, 
            team_id=team_id
        )
        serializer = MatchStatisticsSerializer(stats_obj)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, match_id, team_id):
    # This ensures that if the stats row doesn't exist, it creates it instead of 404ing
        stats_obj, created = MatchStatistics.objects.get_or_create(
        match_id=match_id, 
        team_id=team_id
    )
    
        serializer = MatchStatisticsSerializer(stats_obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from matches.models import Match, MatchPerformance, Player
from .serializers import MatchPerformanceSerializer

class MatchPerformanceListView(APIView):
    """
    GET: List all player performances for a specific match.
    POST: Initialize performance rows for all players in both teams.
    """
    def get(self, request, match_id):
        performances = MatchPerformance.objects.filter(match_id=match_id)
        serializer = MatchPerformanceSerializer(performances, many=True)
        return Response(serializer.data)

    def post(self, request, match_id):
        match = get_object_or_404(Match, id=match_id)
        # Get all players from both teams
        home_players = Player.objects.filter(team=match.home_team)
        away_players = Player.objects.filter(team=match.away_team)
        all_players = home_players | away_players
        
        created_count = 0
        for player in all_players:
            # get_or_create prevents duplicates if you click "Initialize" twice
            obj, created = MatchPerformance.objects.get_or_create(
                match=match,
                player=player
            )
            if created:
                created_count += 1
                
        return Response({"message": f"Initialized {created_count} player rows."}, status=status.HTTP_201_CREATED)

class MatchPerformanceUpdateView(APIView):
    def patch(self, request, pk):
        performance = get_object_or_404(MatchPerformance, pk=pk)
        serializer = MatchPerformanceSerializer(performance, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            
            # --- SYNC TO GLOBAL PLAYER CAREER STATS ---
            player = performance.player
            data = request.data

            # if 'goals' in data:
            #     player.goals += 1
            
            # if 'assists' in data:
            #     player.assists += 1
            
            # if 'saves' in data:
            #     player.saves += 1

            # if 'yellow_cards' in data:
            #     player.yellow_cards += 1

            # if 'red_cards' in data:
            #     player.red_cards += 1

            # Minutes usually needs to be handled as a direct update 
            # or a difference, but here we add the increment sent from React
            if 'minutes_played' in data:
                # If you send { "minutes_played": 1 } from React to increment
                player.played_minutes += int(data['minutes_played'])
                player.matches_played += 1
                

            # Save player once after all checks
            player.save()

            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)