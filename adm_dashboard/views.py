from django.shortcuts import render
from players.models import Player
from teams.models import Team
from accounts.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from matches.models import Match



class AdminDashboardView(APIView):

    permission_classes=[IsAdminUser]

    def get(self,request):

        users_count = User.objects.count()
        players_count=Player.objects.count()
        teams_count = Team.objects.count()

        return Response({
            'users_count':users_count,
            'players_count':players_count,
            'teams_count':teams_count
        })


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .serializers import TeamSerializer, PlayerSerializer,MatchSheduleSerializers

class AdminTeamManagementView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        teams = Team.objects.all().order_by('name')
        serializer = TeamSerializer(teams, many=True, context={'request': request})
        return Response(serializer.data)

    # POST new team
    def post(self, request):
        serializer = TeamSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdminTeamDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]

    # GET specific team + all its players
    def get(self, request, pk):
        try:
            team = Team.objects.get(pk=pk)
            serializer = TeamSerializer(team, context={'request': request})
            return Response(serializer.data)
        except Team.DoesNotExist:
            return Response({"error": "Team not found"}, status=status.HTTP_404_NOT_FOUND)

    # PUT update team info
    def put(self, request, pk):
        team = Team.objects.get(pk=pk)
        serializer = TeamSerializer(team, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE team
    def delete(self, request, pk):
        Team.objects.get(pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# --- PLAYER MANAGEMENT WITHIN TEAMS ---

class AdminPlayerManagementView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self,request):
        players = Player.objects.all()
        serializer = PlayerSerializer(players,many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PlayerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdminPlayerDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]

    # PUT update player stats/info
    def put(self, request, pk):
        player = Player.objects.get(pk=pk)
        serializer = PlayerSerializer(player, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE player
    def delete(self, request, pk):
        Player.objects.get(pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


from django.shortcuts import get_object_or_404

class AdminMatchSheduleView(APIView):
    
    def get(self, request):
        # Ordering by date so the schedule makes sense
        matches = Match.objects.all().order_by('-match_date')
        serializer = MatchSheduleSerializers(matches, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = MatchSheduleSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # Log this in your terminal to see exactly what failed
        print("POST Errors:", serializer.errors) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def put(self, request, pk):
        match_instance = get_object_or_404(Match, pk=pk)
        serializer = MatchSheduleSerializers(match_instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        match_instance = get_object_or_404(Match, pk=pk)
        match_instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
        

        