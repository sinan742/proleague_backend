from django.urls import path
from .views import (
    AdminMatchListCreateView, 
    AdminMatchDetailView, 
    AdminMatchEventCreateView
)

urlpatterns = [
    # List and Create Matches
    path('admin-matches/', AdminMatchListCreateView.as_view(), name='admin-match-list-create'),
    
    # Retrieve, Update, Delete specific Match
    path('admin-matches/<int:pk>/', AdminMatchDetailView.as_view(), name='admin-match-detail'),
    
    # Add Events (Goals/Cards) to a match
    path('admin-matches/<int:match_id>/events/', AdminMatchEventCreateView.as_view(), name='admin-add-event'),
]