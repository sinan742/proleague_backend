from rest_framework import serializers
from teams.models import Team
from players.models import Player

class PlayerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Player
        fields = ['id', 'name', 'position', 'number','photo', 'team']

class TeamSerializer(serializers.ModelSerializer):

    players = PlayerSerializer(many=True, read_only=True, required=False)

    class Meta:
        model = Team
        fields = ['id', 'name', 'logo', 'players','coach_name']