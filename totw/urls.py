from django.urls import path
from .views import AutoTeamOfTheWeekView

urlpatterns = [
    path('team-of-the-week/', AutoTeamOfTheWeekView.as_view(), name='auto-totw'),
]