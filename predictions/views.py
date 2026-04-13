from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.utils import timezone
from .models import Prediction
from .serializers import PredictionSerializer,PredictionHistorySerializer
from matches.models import Match

class PredictionAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    # 1. Get all predictions made by the logged-in user
    def get(self, request):
        # We use prefetch_related to optimize the query for many-to-many fields
        predictions = Prediction.objects.filter(user=request.user).prefetch_related(
            'home_predicted_scorers', 'away_predicted_scorers'
        ).order_by('-created_at')
        serializer = PredictionSerializer(predictions, many=True)
        return Response(serializer.data)

    # 2. Submit a new prediction with multiple scorers (Ticked players)
    def post(self, request):
        # Extract the scorer ID arrays sent from your React frontend checkbox logic
        home_scorer_ids = request.data.get('home_scorers', [])
        away_scorer_ids = request.data.get('away_scorers', [])

        serializer = PredictionSerializer(data=request.data)
        
        if serializer.is_valid():
            match_id = request.data.get('match')
            try:
                match = Match.objects.get(id=match_id)
            except Match.DoesNotExist:
                return Response({"error": "Match not found"}, status=status.HTTP_404_NOT_FOUND)

            # --- KICKOFF CHECK ---
            # Prevents users from predicting once the game starts
            if match.match_date < timezone.now():
                return Response(
                    {"error": "Too late! This match has already started."}, 
                    status=status.HTTP_400_BAD_REQUEST
                )

            # --- DUPLICATE CHECK ---
            # Ensures user only has one entry per match
            if Prediction.objects.filter(user=request.user, match=match).exists():
                return Response(
                    {"error": "You have already predicted this match."}, 
                    status=status.HTTP_400_BAD_REQUEST
                )

            # --- SAVE PROCESS ---
            # 1. Save the basic prediction info (scores)
            prediction = serializer.save(user=request.user)

            # 2. Attach the multiple "ticked" scorers using .set()
            # This works now because the model is ManyToManyField
            if home_scorer_ids:
                prediction.home_predicted_scorers.set(home_scorer_ids)
            
            if away_scorer_ids:
                prediction.away_predicted_scorers.set(away_scorer_ids)

            # 3. Final Step: Re-serialize the object so the response contains the scorers
            # This ensures your frontend gets the updated list of IDs back
            final_data = PredictionSerializer(prediction).data
            return Response(final_data, status=status.HTTP_201_CREATED)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# predictions/views.py
class PredictionHistoryAPIView(APIView):

    def get(self, request):
        # We only want to show history for matches that are FINISHED 
        # or predictions that have been PROCESSED
        history = Prediction.objects.filter(
            user=request.user, 
            is_processed=True
        ).order_by('-match__match_date')
        
        serializer = PredictionHistorySerializer(history, many=True)
        return Response(serializer.data)