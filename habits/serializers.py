from datetime import date

from rest_framework import serializers

from .models import Habit, HabitLog


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = [
            'id',
            'name',
            'description',
            'frequency',
            'target_days',
            'is_active',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class HabitLogSerializer(serializers.ModelSerializer):
    date = serializers.DateField(default=date.today)

    class Meta:
        model = HabitLog
        fields = ['id', 'habit', 'date', 'completed', 'notes', 'created_at']
        read_only_fields = ['id', 'habit', 'created_at']
