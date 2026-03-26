from django.db import models
from teams.models import Team
from players.models import Player

class Match(models.Model):
    home_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='home_matches')
    away_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='away_mathces')

    match_date = models.DateTimeField()
    stadium = models.CharField(max_length=255)
    
    # Live/Completed Status
    is_completed = models.BooleanField(default=False)
    home_score = models.IntegerField(default=0)
    away_score = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.home_team.name} {self.home_score} - {self.away_score} {self.away_team.name}"

class MatchPerformance(models.Model):
    """Tracks what a specific player did in ONE specific match"""
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='performances')
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='performances')
    goals = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    saves = models.IntegerField(default=0)  # For GKs
    yellow_cards = models.IntegerField(default=0)
    red_cards = models.IntegerField(default=0)
    minutes_played = models.IntegerField(default=90)

    # Match status
    shots = models.PositiveIntegerField(default=0)
    shots_on_target = models.PositiveIntegerField(default=0)
    passes = models.PositiveIntegerField(default=0)
    ball_position = models.FloatField(default=0.0) # Percentage
    corners = models.PositiveIntegerField(default=0)
    offsides = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.player.name} in {self.match}"