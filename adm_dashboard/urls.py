from django.urls import path
from .views import AdminDashboardView,AdminPlayerManagementView,AdminPlayerDetailView,AdminTeamDetailView,AdminTeamManagementView,AdminMatchSheduleView

urlpatterns=[
  path('admin-dashboard/',AdminDashboardView.as_view()),
  path('admin-teams/',AdminTeamManagementView.as_view()),
  path('admin-teams/<int:pk>/',AdminTeamDetailView.as_view()),
  path('admin-players/',AdminPlayerManagementView.as_view()),
  path('admin-players/<int:pk>/',AdminPlayerDetailView.as_view()),
  path('admin-match-shedule/',AdminMatchSheduleView.as_view()),
  path('admin-match-shedule/<int:pk>/',AdminMatchSheduleView.as_view()),






]