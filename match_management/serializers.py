from rest_framework import serializers
from matches.models import MatchEvent,Match

class MatchEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = MatchEvent
        fields = [
            'id', 'match', 'player_name', 
            'event_type', 'minute', 'team_side'
        ]

    def validate_minute(self, value):
        """Ensure the minute is realistic for a football match."""
        if value < 0 or value > 90: # Allowing for long extra time
            raise serializers.ValidationError("Minute must be between 0 and 130.")
        return value


class MatchSerializer(serializers.ModelSerializer):
    # Pulling data from the related Team model for the React UI
    home_team_name = serializers.ReadOnlyField(source='home_team.name')
    away_team_name = serializers.ReadOnlyField(source='away_team.name')
    
    # We use ImageField to ensure the full URL is sent to the frontend
    home_team_logo = serializers.ReadOnlyField(source='home_team.logo', read_only=True)
    away_team_logo = serializers.ReadOnlyField(source='away_team.logo', read_only=True)
    
    # Nested list of goals/cards for the match timeline
    events = MatchEventSerializer(many=True, read_only=True)

    class Meta:
        model = Match
        fields = [
            'id', 
            'home_team', 'away_team', 
            'home_team_name', 'away_team_name',
            'home_team_logo', 'away_team_logo',
            'match_date', 'match_time', 'stadium', 
            'status', 'home_score', 'away_score', 
            'current_minute', 'is_paused', 'is_completed',
            'events'
        ]

    def validate(self, data):
        """
        Custom validation to ensure teams are distinct.
        Handles both initial creation and partial updates.
        """
        # Get teams from data or existing instance
        home = data.get('home_team') or (self.instance.home_team if self.instance else None)
        away = data.get('away_team') or (self.instance.away_team if self.instance else None)

        if home and away and home == away:
            raise serializers.ValidationError({
                "away_team": "A team cannot play against itself."
            })
        return data    
