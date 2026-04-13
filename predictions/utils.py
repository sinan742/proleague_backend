# predictions/utils.py
from django.db import transaction
from .models import Prediction
from matches.models import MatchPerformance 

def distribute_rewards(match):
    predictions = Prediction.objects.filter(match=match, is_processed=False)
    actual_scorers = set(MatchPerformance.objects.filter(match=match, goals__gt=0).values_list('player_id', flat=True))

    for pred in predictions:
        earned_points = 0
        
        # Score Points
        if int(pred.home_score_guess) == int(match.home_score) and \
           int(pred.away_score_guess) == int(match.away_score):
            earned_points += 50
        
        # Scorer Points (10 per correct tick)
        for scorer in pred.home_predicted_scorers.all():
            if scorer.id in actual_scorers:
                earned_points += 10
                
        for scorer in pred.away_predicted_scorers.all():
            if scorer.id in actual_scorers:
                earned_points += 10

        with transaction.atomic():
            user = pred.user
            user.points += earned_points
            user.save()
            pred.points_awarded = earned_points
            pred.is_processed = True
            pred.save()