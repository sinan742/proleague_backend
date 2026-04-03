from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.shortcuts import get_object_or_404
from matches.models import Match,MatchEvent
from .serializers import MatchSerializer,MatchEventSerializer

class AdminMatchListCreateView(APIView):
    """
    GET: List all matches
    POST: Schedule a new match
    """
    permission_classes = [permissions.IsAdminUser]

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
    permission_classes = [permissions.IsAdminUser]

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
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, match_id):
        # Inject match_id into the data before validating
        data = request.data.copy()
        data['match'] = match_id
        
        serializer = MatchEventSerializer(data=data)
        if serializer.is_valid():
            # This save() call triggers the WebSocket broadcast in your model
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)    