from django.urls import path
from .views import (
    MatchListCreateAPIView, 
    MatchDetailAPIView, 
    CompleteMatchAPIView, 
    PerformanceCreateAPIView,
    LeagueTableAPIView
)

urlpatterns = [
    path('matches/', MatchListCreateAPIView.as_view(), name='match-list'),
    path('matches/<int:pk>/', MatchDetailAPIView.as_view(), name='match-detail'),
    path('matches/<int:pk>/complete/', CompleteMatchAPIView.as_view(), name='match-complete'),
    path('performances/add/', PerformanceCreateAPIView.as_view(), name='performance-add'),
    path('league-table/',LeagueTableAPIView.as_view())
]