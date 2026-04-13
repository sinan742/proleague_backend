# predictions/serializers.py
from rest_framework import serializers
from .models import Prediction

class PredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prediction
        fields = [
            'id', 'match', 'home_score_guess', 'away_score_guess', 
            'home_predicted_scorers', 'away_predicted_scorers', 'points_awarded'
        ]
        read_only_fields = ['points_awarded']


# predictions/serializers.py
class PredictionHistorySerializer(serializers.ModelSerializer):
    # Fetching extra details from the related Match model
    # match_name = serializers.CharField(source='match.__str__', read_only=True)
    home_team_logo = serializers.URLField(source='match.home_team.logo',read_only=True)
    away_team_logo = serializers.ReadOnlyField(source='match.away_team.logo')
    home_team_name = serializers.ReadOnlyField(source='match.home_team.name')
    away_team_name = serializers.ReadOnlyField(source='match.away_team.name')
    status = serializers.CharField(source='match.status', read_only=True)

    class Meta:
        model = Prediction
        fields = [
            'id', 'match_name', 'home_team_logo', 'away_team_logo', 
            'home_score_guess', 'away_score_guess', 'points_awarded', 
            'is_processed', 'status', 'created_at','home_team_name'
        ]