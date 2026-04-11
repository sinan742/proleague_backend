from rest_framework import serializers
from matches.models import MatchEvent, Match, MatchStatistics
from players.serializers import PlayerSerializer # Ensure you have this created

class MatchEventSerializer(serializers.ModelSerializer):
    # This allows us to send the ID from React but see the name in GET requests
    player_name = serializers.CharField(max_length=100)

    class Meta:
        model = MatchEvent
        fields = [
            'id', 'match', 'player_name', 
            'event_type', 'minute', 'team_side'
        ]

    def validate_minute(self, value):
        """Ensure the minute is realistic for a football match."""
        if value < 0 or value > 130:
            raise serializers.ValidationError("Minute must be between 0 and 130.")
        return value


class MatchStatisticsSerializer(serializers.ModelSerializer):
    team_name = serializers.ReadOnlyField(source='team.name')

    class Meta:
        model = MatchStatistics
        fields = [
            'id', 'match', 'team', 'team_name', 
            'possession', 'shots', 'shots_on_target', 
            'passes', 'pass_accuracy', 'fouls', 'corners'
        ]


class MatchSerializer(serializers.ModelSerializer):
    # Pulling data from the related Team model for the React UI
    home_team_name = serializers.ReadOnlyField(source='home_team.name')
    away_team_name = serializers.ReadOnlyField(source='away_team.name')
    
    # Image URLs for logos
    home_team_logo = serializers.ReadOnlyField(source='home_team.logo', read_only=True)
    away_team_logo = serializers.ReadOnlyField(source='away_team.logo', read_only=True)
    
    # --- THE FIX FOR YOUR DROPDOWNS ---
    # This reaches into the Team model to get its players
    # Adjust 'players' or 'player_set' depending on your Player model's related_name
    home_team_players = PlayerSerializer(source='home_team.players', many=True, read_only=True)
    away_team_players = PlayerSerializer(source='away_team.players', many=True, read_only=True)
    
    # Nested list of goals/cards for the match timeline
    events = MatchEventSerializer(many=True, read_only=True)
    stastastics= MatchStatisticsSerializer(many =True , read_only=True)

    class Meta:
        model = Match
        fields = [
            'id', 
            'home_team', 'away_team', 
            'home_team_name', 'away_team_name',
            'home_team_logo', 'away_team_logo',
            'home_team_players', 'away_team_players',
            'match_date', 'match_time', 'stadium', 
            'status', 'home_score', 'away_score', 
            'current_minute', 'is_paused', 'is_completed',
            'events','stastastics'
        ]

    def validate(self, data):
        """
        Custom validation to ensure teams are distinct.
        """
        # Get teams from data or existing instance
        home = data.get('home_team') or (self.instance.home_team if self.instance else None)
        away = data.get('away_team') or (self.instance.away_team if self.instance else None)

        if home and away and home == away:
            raise serializers.ValidationError({
                "away_team": "A team cannot play against itself."
            })
        return data

from rest_framework import serializers
from matches.models import MatchPerformance

class MatchPerformanceSerializer(serializers.ModelSerializer):
    player_name = serializers.ReadOnlyField(source='player.name')
    player_number = serializers.ReadOnlyField(source='player.number')
    player_position = serializers.ReadOnlyField(source='player.position')
    player_photo = serializers.ReadOnlyField(source='player.photo', read_only=True)

    class Meta:
        model = MatchPerformance
        fields = [
            'id', 'match', 'player', 'player_name', 'player_number', 
            'player_position', 'goals', 'assists', 'saves', 
            'yellow_cards', 'red_cards', 'minutes_played','player_photo'
        ]    