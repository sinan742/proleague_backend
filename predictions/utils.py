# predictions/utils.py
from matches.models import MatchPerformance # Import your performance model
from .models import Prediction
from django.db import transaction

def distribute_rewards(match):
    predictions = Prediction.objects.filter(match=match, is_processed=False)
    
    # Direct Query Approach (Safest way to avoid the AttributeError)
    actual_scorers = MatchPerformance.objects.filter(
        match=match, 
        goals__gt=0
    ).values_list('player_id', flat=True)

    actual_scorers = list(actual_scorers)

    for pred in predictions:
        earned_points = 0
        
        # Exact Score Match
        if int(pred.home_score_guess) == int(match.home_score) and \
           int(pred.away_score_guess) == int(match.away_score):
            earned_points += 50
        
        # Scorer Match
        if pred.predicted_scorer and pred.predicted_scorer.id in actual_scorers:
            earned_points += 20

        with transaction.atomic():
            user = pred.user
            user.points += earned_points
            user.save()
            
            pred.points_awarded = earned_points
            pred.is_processed = True
            pred.save()