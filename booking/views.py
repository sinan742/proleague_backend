from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Booking
from predictions.models import VoucherPool

class BookTicketView(APIView):
    def post(self, request):
        user = request.user
        match_id = request.data.get('match_id')
        stand = request.data.get('stand')
        voucher_code = request.data.get('voucher_code') # Optional

        # 1. Define Standard Pricing
        pricing = {'VIP': 2000, 'GENERAL': 500, 'NORTH': 700}
        final_price = pricing.get(stand, 500)
        used_voucher = None

        # 2. Check for Free Ticket Voucher
        if voucher_code:
            try:
                voucher = VoucherPool.objects.get(
                    code=voucher_code, 
                    winner=user, 
                    reward_type='TICKET', 
                    is_claimed=True
                )
                
                # Check if this voucher was already used
                if Booking.objects.filter(applied_voucher=voucher).exists():
                    return Response({"error": "This voucher has already been used!"}, status=400)
                
                # If valid, set price to 0
                final_price = 0
                used_voucher = voucher
            except VoucherPool.DoesNotExist:
                return Response({"error": "Invalid or unauthorized voucher code."}, status=400)

        # 3. Create the Booking
        booking = Booking.objects.create(
            user=user,
            match_id=match_id,
            stand=stand,
            seat_number=f"S-{Booking.objects.count() + 1}", # Simple auto-seat
            price_paid=final_price,
            applied_voucher=used_voucher,
            is_confirmed=True
        )

        return Response({
            "message": "Booking Successful!",
            "booking_id": booking.id,
            "final_price": final_price,
            "is_free": final_price == 0
        })