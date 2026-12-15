from datetime import date, timedelta

from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Habit, HabitLog
from .serializers import HabitLogSerializer, HabitSerializer


def _calculate_streaks(completed_dates):
    """Return (current_streak, best_streak) from a sorted-desc list of dates."""
    if not completed_dates:
        return 0, 0

    date_set = set(completed_dates)
    today = date.today()

    # Current streak: consecutive days ending today or yesterday.
    current_streak = 0
    cursor = today if today in date_set else today - timedelta(days=1)
    while cursor in date_set:
        current_streak += 1
        cursor -= timedelta(days=1)

    # Best streak across all logged completed dates.
    sorted_asc = sorted(date_set)
    best_streak = 1
    run = 1
    for i in range(1, len(sorted_asc)):
        if sorted_asc[i] == sorted_asc[i - 1] + timedelta(days=1):
            run += 1
            best_streak = max(best_streak, run)
        else:
            run = 1

    return current_streak, best_streak


class HabitListCreateView(generics.ListCreateAPIView):
    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class HabitDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save(update_fields=['is_active', 'updated_at'])


class HabitLogListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        habit = get_object_or_404(Habit, pk=pk, user=request.user)
        logs = habit.logs.all()
        serializer = HabitLogSerializer(logs, many=True)
        return Response(serializer.data)

    def post(self, request, pk):
        habit = get_object_or_404(Habit, pk=pk, user=request.user)
        serializer = HabitLogSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        log_date = serializer.validated_data['date']
        log, created = HabitLog.objects.update_or_create(
            habit=habit,
            date=log_date,
            defaults={
                'completed': serializer.validated_data.get('completed', True),
                'notes': serializer.validated_data.get('notes', ''),
            },
        )
        out = HabitLogSerializer(log)
        return Response(
            out.data,
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )


class HabitStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        habit = get_object_or_404(Habit, pk=pk, user=request.user)
        total_logs = habit.logs.count()
        completed_dates = list(
            habit.logs.filter(completed=True).values_list('date', flat=True)
        )
        completed_count = len(completed_dates)
        current_streak, best_streak = _calculate_streaks(completed_dates)
        completion_rate = (
            round((completed_count / total_logs) * 100, 2) if total_logs else 0.0
        )

        return Response(
            {
                'habit_id': habit.id,
                'habit_name': habit.name,
                'current_streak': current_streak,
                'best_streak': best_streak,
                'total_logs': total_logs,
                'completed_logs': completed_count,
                'completion_rate': completion_rate,
            }
        )


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = date.today()
        active_habits = Habit.objects.filter(user=request.user, is_active=True)
        today_logs = {
            log.habit_id: log
            for log in HabitLog.objects.filter(habit__in=active_habits, date=today)
        }

        items = []
        completed_today = 0
        for habit in active_habits:
            log = today_logs.get(habit.id)
            is_completed = bool(log and log.completed)
            if is_completed:
                completed_today += 1
            items.append(
                {
                    'id': habit.id,
                    'name': habit.name,
                    'frequency': habit.frequency,
                    'completed_today': is_completed,
                }
            )

        return Response(
            {
                'date': today.isoformat(),
                'total_active_habits': active_habits.count(),
                'completed_today': completed_today,
                'habits': items,
            }
        )
