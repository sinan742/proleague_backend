from django.db import models
from django.conf import settings
from matches.models import Match, Player

class Prediction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    match = models.ForeignKey(Match, on_delete=models.CASCADE)
    
    home_score_guess = models.IntegerField()
    away_score_guess = models.IntegerField()
    
    # FIX: Changed from ForeignKey to ManyToManyField
    home_predicted_scorers = models.ManyToManyField(
        Player, blank=True, related_name="home_scorer_preds"
    )
    away_predicted_scorers = models.ManyToManyField(
        Player, blank=True, related_name="away_scorer_preds"
    )
    
    points_awarded = models.IntegerField(default=0)
    is_processed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'match')

    def __str__(self):
        return f"{self.user.email} - {self.match}"

from django.db import models
from django.conf import settings

class VoucherPool(models.Model):
    REWARD_CHOICES = [
        ('KIT', 'Football Kit'),
        ('TICKET', 'Free Match Ticket'),
        ('DISCOUNT', 'Store Discount'),
    ]
    
    code = models.CharField(max_length=50, unique=True)
    reward_type = models.CharField(max_length=20, choices=REWARD_CHOICES)
    points_cost = models.IntegerField(default=500)
    is_claimed = models.BooleanField(default=False)
    winner = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name="my_vouchers"
    )
    claimed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.reward_type} - {self.code}"    