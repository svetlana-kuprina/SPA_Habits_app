from rest_framework import serializers
from habits.models import PleasantHabits, HealthyHabits


class PleasantHabitsSerializer(serializers.ModelSerializer):
    """Сериалайзер PleasantHabits"""
    class Meta:
        model = PleasantHabits
        fields = '__all__'


class HealthyHabitsSerializer(serializers.ModelSerializer):
    """Сериалайзер HealthyHabits"""
    class Meta:
        model = HealthyHabits
        fields = '__all__'
