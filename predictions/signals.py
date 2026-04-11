# predictions/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from matches.models import Match
from .utils import distribute_rewards

@receiver(post_save, sender=Match)
def trigger_rewards_on_finish(sender, instance, created, **kwargs):
    """
    Automatically triggers distribute_rewards when a match status is set to 'Finished'.
    """
    # Check if the status is finished (adjust 'Finished' to match your choice exactly)
    if instance.status == 'Finished' or instance.status == 'finished':
        print(f"Match {instance.id} finished. Distributing rewards...")
        distribute_rewards(instance)