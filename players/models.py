from django.db import models
from teams.models import Team

class Player(models.Model):
    POSITIONS = (
        ('GK', 'Goalkeeper'),
        ('DF', 'Defender'),
        ('MF', 'Midfielder'),
        ('FW', 'Forward'),
    )

    # Basic Info
    name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')
    number = models.IntegerField()
    position = models.CharField(max_length=2, choices=POSITIONS)
    photo = models.URLField(max_length=500, null=True, blank=True)
    
    # Career Stats (Offensive & Goalkeeping)
    goals = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    saves = models.IntegerField(default=0)

    # Discipline & Participation (New Fields)
    matches_played = models.IntegerField(default=0)
    played_minutes = models.IntegerField(default=0)
    yellow_cards = models.IntegerField(default=0)
    red_cards = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} (#{self.number}) - {self.team.name}"