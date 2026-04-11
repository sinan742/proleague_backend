from django.db import models
from django.conf import settings
from matches.models import Match, Player

class Prediction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    match = models.ForeignKey(Match, on_delete=models.CASCADE)
    
    # Guesses
    home_score_guess = models.IntegerField()
    away_score_guess = models.IntegerField()
    predicted_scorer = models.ForeignKey(Player, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Status
    points_awarded = models.IntegerField(default=0)
    is_processed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'match') # Prevent duplicate predictions

    def __str__(self):
        return f"{self.user.email} - {self.match}"