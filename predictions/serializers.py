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
from rest_framework import serializers
from .models import Prediction

class PredictionHistorySerializer(serializers.ModelSerializer):
    # Fetching team details through the Match relationship
    home_team_logo = serializers.URLField(source='match.home_team.logo', read_only=True)
    away_team_logo = serializers.URLField(source='match.away_team.logo', read_only=True)
    home_team_name = serializers.ReadOnlyField(source='match.home_team.name')
    away_team_name = serializers.ReadOnlyField(source='match.away_team.name')
    
    # Using a MethodField for match_name to ensure it's a clean string
    match_name = serializers.SerializerMethodField()
    
    # Ensuring match status is available (Scheduled, Finished, etc.)
    status = serializers.CharField(source='match.status', read_only=True)

    class Meta:
        model = Prediction
        fields = [
            'id', 
            'match_name', 
            'home_team_logo', 
            'away_team_logo', 
            'home_team_name',
            'away_team_name',
            'home_score_guess', 
            'away_score_guess', 
            'points_awarded', 
            'is_processed', 
            'status', 
            'created_at'
        ]

    def get_match_name(self, obj):
        # This returns a string like "Barcelona vs Real Madrid"
        try:
            return f"{obj.match.home_team.name} vs {obj.match.away_team.name}"
        except:
            return "Unknown Match"