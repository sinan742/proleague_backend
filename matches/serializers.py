from rest_framework import serializers
from .models import Match, MatchPerformance
from teams.models import Team
from players.models import Player

class PerformanceSerializer(serializers.ModelSerializer):
    # These fields allow us to see player names and numbers without extra API calls
    player_name = serializers.ReadOnlyField(source='player.name')
    player_number = serializers.ReadOnlyField(source='player.number')
    player_photo = serializers.ReadOnlyField(source='player.photo')

    class Meta:
        model = MatchPerformance
        fields = [
            'id', 'player', 'player_name', 'player_number', 'player_photo',
            'goals', 'assists', 'saves', 'yellow_cards', 'red_cards', 'minutes_played'
        ]

class MatchSerializer(serializers.ModelSerializer):
    # Nested data for the Teams
    home_team_name = serializers.ReadOnlyField(source='home_team.name')
    home_team_logo = serializers.ReadOnlyField(source='home_team.logo')
    away_team_name = serializers.ReadOnlyField(source='away_team.name')
    away_team_logo = serializers.ReadOnlyField(source='away_team.logo')
    
    # This nests the MatchPerformance records inside the Match response
    performances = PerformanceSerializer(many=True, read_only=True)

    class Meta:
        model = Match
        fields = [
            'id', 'home_team', 'home_team_name', 'home_team_logo',
            'away_team', 'away_team_name', 'away_team_logo',
            'match_date', 'stadium', 'is_completed', 
            'home_score', 'away_score', 'performances','status'
        ]

from rest_framework import serializers
from .models import Match, MatchStatistics,MatchEvent

class MatchEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = MatchEvent
        fields = ['id', 'player_name', 'event_type', 'minute', 'team_side']

class MatchStatisticsSerializer(serializers.ModelSerializer):
    team_name = serializers.ReadOnlyField(source='team.name')

    class Meta:
        model = MatchStatistics
        fields = ['id', 'team', 'team_name', 'possession', 'shots', 'shots_on_target', 'passes']

class MatchDetailSerializer(serializers.ModelSerializer):

    home_team_name = serializers.ReadOnlyField(source='home_team.name')
    home_team_logo = serializers.ReadOnlyField(source='home_team.logo')
    away_team_name = serializers.ReadOnlyField(source='away_team.name')
    away_team_logo = serializers.ReadOnlyField(source='away_team.logo')
    
    performances = PerformanceSerializer(many=True, read_only=True)
    events = MatchEventSerializer(many=True, read_only=True)
    
    statistics = MatchStatisticsSerializer(many=True, read_only=True, source='stats')

    class Meta:
        model = Match
        fields = [
            'id', 
            'home_team_name', 'home_team_logo', 'home_score',
            'away_team_name', 'away_team_logo', 'away_score',
            'match_date', 'stadium', 'is_completed',
            'statistics', 'performances','current_minute','events', 'match_time', 'status'
        ]