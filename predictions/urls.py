from django.urls import path
from .views import PredictionAPIView,ClaimVoucherAPIView,MyVoucherHistoryAPIView

urlpatterns = [
    path('my-predictions/', PredictionAPIView.as_view(), name='prediction-game'),
    path('predictions-history/', PredictionAPIView.as_view(), name='prediction-history'),
    path('claim-voucher/', ClaimVoucherAPIView.as_view(), name='prediction-voucher'),
    path('voucher-history/', MyVoucherHistoryAPIView.as_view(), name='voucher-history'),



]