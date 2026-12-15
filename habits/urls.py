from django.urls import path

from .views import (
    DashboardView,
    HabitDetailView,
    HabitListCreateView,
    HabitLogListCreateView,
    HabitStatsView,
)

urlpatterns = [
    path('habits/', HabitListCreateView.as_view(), name='habit-list-create'),
    path('habits/<int:pk>/', HabitDetailView.as_view(), name='habit-detail'),
    path('habits/<int:pk>/logs/', HabitLogListCreateView.as_view(), name='habit-logs'),
    path('habits/<int:pk>/stats/', HabitStatsView.as_view(), name='habit-stats'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]
