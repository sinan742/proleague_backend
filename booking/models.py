from django.db import models
from django.conf import settings
# Importing Match from your matches app (ensure the app name is correct)
# from matches.models import Match 

class Booking(models.Model):
    STAND_CHOICES = [
        ('VIP', 'VIP Stand (West)'),
        ('GENERAL', 'General Stand (East)'),
        ('NORTH', 'North Stand (Goal)'),
        ('SOUTH', 'South Stand (Goal)'),
    ]

    # Correct way to reference a custom user model
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    
    # Assuming your match app is named 'matches'
    match = models.ForeignKey(
        'matches.Match', 
        on_delete=models.CASCADE,
        related_name='match_bookings'
    )
    
    stand = models.CharField(
        max_length=20, 
        choices=STAND_CHOICES, 
        default='GENERAL'
    )
    
    # We use a OneToOneField for the voucher so a specific voucher 
    # can only ever be used for ONE specific booking.
    applied_voucher = models.OneToOneField(
        'predictions.VoucherPool', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='redemption_booking'
    )

    seat_number = models.CharField(max_length=10, blank=True, null=True)
    price_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    booking_date = models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField(default=True)

    class Meta:
        ordering = ['-booking_date']

    def __str__(self):
        return f"{self.user.username} - {self.match} ({self.stand})"