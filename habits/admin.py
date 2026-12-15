from django.contrib import admin

from .models import Habit, HabitLog, UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'timezone', 'daily_goal_reminder', 'created_at')


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'frequency', 'is_active', 'created_at')
    list_filter = ('frequency', 'is_active')
    search_fields = ('name', 'user__username')


@admin.register(HabitLog)
class HabitLogAdmin(admin.ModelAdmin):
    list_display = ('habit', 'date', 'completed', 'created_at')
    list_filter = ('completed', 'date')
