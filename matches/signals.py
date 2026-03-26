from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Match,MatchPerformance

@receiver(post_save, sender=Match)
def update_career_stats_on_completion(sender, instance, **kwargs):
    # Only update stats if the match is marked as completed
    if instance.is_completed:
        # Get all performance records for this match
        match_stats = MatchPerformance.objects.filter(match=instance)
        
        for record in match_stats:
            player = record.player
            # Update the career totals in the Player model
            player.goals += record.goals
            player.assists += record.assists
            player.saves += record.saves
            player.yellow_cards += record.yellow_cards
            player.red_cards += record.red_cards
            player.matches_played += 1
            player.played_minutes += record.minutes_played
            player.save()