from django.urls import path
from .views import TeamApiview,TeamDetailView

urlpatterns=[
  path('teams/',TeamApiview.as_view()),
  path('teams/<int:pk>/',TeamDetailView.as_view())
  

]