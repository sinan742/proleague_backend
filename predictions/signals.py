from django.db.models.signals import post_save
from django.dispatch import receiver
from matches.models import Match
from .utils import distribute_rewards

@receiver(post_save, sender=Match)
def trigger_rewards_on_finish(sender, instance, created, **kwargs):
    """
    Automatically triggers rewards when Match status is updated to Finished.
    """
    # Check if status is finished
    if instance.status and instance.status.lower() == 'finished':
        print(f"Automatic Trigger: Match {instance.id} finished. Processing points...")
        distribute_rewards(instance)