from django.urls import path
from .views import (
    AdminMatchListCreateView, 
    AdminMatchDetailView, 
    AdminMatchEventCreateView,
    AdminMatchStatisticsUpdateView,
    MatchPerformanceListView,
    MatchPerformanceUpdateView
)

urlpatterns = [
    # List and Create Matches
    path('admin-matches/', AdminMatchListCreateView.as_view(), name='admin-match-list-create'),
    
    # Retrieve, Update, Delete specific Match
    path('admin-matches/<int:pk>/', AdminMatchDetailView.as_view(), name='admin-match-detail'),
    
    # Add Events (Goals/Cards) to a match
    path('admin-matches/<int:match_id>/events/', AdminMatchEventCreateView.as_view(), name='admin-add-event'),

   path('admin-matches/<int:match_id>/team/<int:team_id>/stats/', 
         AdminMatchStatisticsUpdateView.as_view(), name='admin-match-stats-update'),

         path('admin-matches/<int:match_id>/performances/', MatchPerformanceListView.as_view(), name='match-performance-list'),
    
    # Update a specific row (e.g., adding a save for a GK)
    path('admin-performances/<int:pk>/', MatchPerformanceUpdateView.as_view(), name='match-performance-update'),
    

    
]