from rest_framework import serializers
from .models import Player

class PlayerSerializer(serializers.ModelSerializer):
    team_name = serializers.ReadOnlyField(source='team.name')

    class Meta:
        model = Player
        fields = '__all__'