from django.db import models
from teams.models import Team
from players.models import Player
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.utils import timezone

class Match(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('live', 'Live'),
        ('half_time', 'Half Time'),
        ('finished', 'Finished'),
    ]

    home_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='home_matches')
    away_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='away_mathces')

    match_date = models.DateTimeField()
    stadium = models.CharField(max_length=255)
    
    # Live/Completed Status
    is_completed = models.BooleanField(default=False)
    home_score = models.IntegerField(default=0)
    away_score = models.IntegerField(default=0)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')

    match_date = models.DateTimeField(default=timezone.now)
    match_time = models.DateTimeField(default=timezone.now)

    current_minute = models.IntegerField(default=0)
    is_paused = models.BooleanField(default=True)

class MatchEvent(models.Model):

    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='events')
    player_name = models.CharField(max_length=100)
    event_type = models.CharField(max_length=50) 
    minute = models.IntegerField()
    team_side = models.CharField(max_length=10) 

    def save(self, *args, **kwargs):

        if self.event_type.lower() == 'goal':
            if self.team_side == 'home':
                self.match.home_score += 1
            else:
                self.match.away_score += 1
            self.match.save()
            
        
        super().save(*args, **kwargs)

        # 2. BROADCAST TO WEBSOCKET
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            f'match_{self.match.id}',
            {
                'type': 'match_update', # This calls the method in consumers.py
                'data': {
                    'home_score': self.match.home_score,
                    'away_score': self.match.away_score,
                    'player': self.player_name,
                    'type': self.event_type,
                    'minute': self.minute
                }
            }
        )
class MatchPerformance(models.Model):

    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='performances')
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='performances')
    goals = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    saves = models.IntegerField(default=0)  
    yellow_cards = models.IntegerField(default=0)
    red_cards = models.IntegerField(default=0)
    minutes_played = models.IntegerField(default=90)

   

    def __str__(self):
        return f"{self.player.name} in {self.match}"


class MatchStatistics(models.Model):

    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="stats")
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    
    possession = models.IntegerField(default=0) 
    shots = models.IntegerField(default=0)
    shots_on_target = models.IntegerField(default=0)
    passes = models.IntegerField(default=0)
    
    pass_accuracy = models.IntegerField(default=0)
    fouls = models.IntegerField(default=0)
    corners = models.IntegerField(default=0)

    class Meta:
        unique_together = ('match', 'team') 

    def __str__(self):
        return f"{self.team.name} stats for {self.match}"