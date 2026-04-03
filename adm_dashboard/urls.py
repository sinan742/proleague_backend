from django.urls import path
from .views import AdminDashboardView,AdminPlayerManagementView,AdminPlayerDetailView,AdminTeamDetailView,AdminTeamManagementView

urlpatterns=[
  path('admin-dashboard/',AdminDashboardView.as_view()),
  path('admin-teams/',AdminTeamManagementView.as_view()),
  path('admin-teams/<int:pk>/',AdminTeamDetailView.as_view()),
  path('admin-players/',AdminPlayerManagementView.as_view()),
  path('admin-players/<int:pk>/',AdminPlayerDetailView.as_view()),




]