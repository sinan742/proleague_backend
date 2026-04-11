from django.urls import path
from .views import PredictionAPIView

urlpatterns = [
    path('my-predictions/', PredictionAPIView.as_view(), name='prediction-game'),
]