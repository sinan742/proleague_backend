from rest_framework import serializers
from .models import Prediction

class PredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prediction
        fields = ['id', 'match', 'home_score_guess', 'away_score_guess', 'predicted_scorer', 'points_awarded']
        read_only_fields = ['points_awarded']