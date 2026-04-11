from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.utils import timezone
from .models import Prediction
from .serializers import PredictionSerializer
from matches.models import Match

class PredictionAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    # 1. Get all predictions made by the logged-in user
    def get(self, request):
        predictions = Prediction.objects.filter(user=request.user).order_by('-created_at')
        serializer = PredictionSerializer(predictions, many=True)
        return Response(serializer.data)

    # 2. Submit a new prediction
    def post(self, request):
        serializer = PredictionSerializer(data=request.data)
        
        if serializer.is_valid():
            match_id = request.data.get('match')
            try:
                match = Match.objects.get(id=match_id)
            except Match.DoesNotExist:
                return Response({"error": "Match not found"}, status=status.HTTP_404_NOT_FOUND)

            # --- KICKOFF CHECK ---
            if match.match_date < timezone.now():
                return Response(
                    {"error": "Too late! This match has already started."}, 
                    status=status.HTTP_400_BAD_REQUEST
                )

            # --- DUPLICATE CHECK ---
            if Prediction.objects.filter(user=request.user, match=match).exists():
                return Response(
                    {"error": "You have already predicted this match."}, 
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Save with current user
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)