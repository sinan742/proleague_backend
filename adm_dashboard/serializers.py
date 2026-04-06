from rest_framework import serializers
from teams.models import Team
from players.models import Player
from matches.models import Match

class PlayerSerializer(serializers.ModelSerializer):

    team_name = serializers.ReadOnlyField(source='team.name')
    team = serializers.PrimaryKeyRelatedField(
        queryset=Team.objects.all(), 
        required=False, 
        allow_null=True
    )

    class Meta:
        model = Player
        fields = ['id', 'name', 'position', 'number','photo', 'team_name','team']

class TeamSerializer(serializers.ModelSerializer):

    players = PlayerSerializer(many=True, read_only=True, required=False)

    class Meta:
        model = Team
        fields = ['id', 'name', 'logo', 'players','coach_name']


class MatchSheduleSerializers(serializers.ModelSerializer):
    # These are for showing the names in the React table
    home_team_name = serializers.ReadOnlyField(source='home_team.name')
    away_team_name = serializers.ReadOnlyField(source='away_team.name')

    class Meta:
        model = Match
        fields = [
            'id', 'home_team', 'away_team', 'home_team_name', 
            'away_team_name', 'match_date', 'match_time', 'stadium', 'status','home_score','away_score',
        ]

    # Optional: Add validation to prevent a team playing itself
    def validate(self, data):
        if data.get('home_team') == data.get('away_team'):
            raise serializers.ValidationError("Home team and Away team cannot be the same.")
        return data