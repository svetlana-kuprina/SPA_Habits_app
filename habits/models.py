from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

from users.models import CustomUser


class PleasantHabits(models.Model):
    """Модель: Приятные привычки или вознаграждения"""

    owner = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Владелец",
                              help_text="Укажите создателя привычки")

    action = models.CharField(max_length=255, verbose_name="Привычка или вознаграждение",
                              help_text="Действие, которое представляет собой привычка или вознаграждение")

    habit_award = models.BooleanField(default=False, verbose_name="Да если Привычка",
                                      help_text="Укажите если это привычка, в противном случае вознаграждение")

    publicity = models.BooleanField(default=False, verbose_name="Публичность",
                                    help_text="Признак публичности")

    def __str__(self):
        return self.action

    class Meta:
        verbose_name = "Приятная привычка или вознаграждение"
        verbose_name_plural = "Приятные привычки или вознаграждения"
        ordering = ["action"]


class HealthyHabits(models.Model):
    """Модель: Полезные привычки"""

    owner = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Владелец",
                              help_text="Укажите создателя привычки")

    location = models.CharField(max_length=250, null=True, blank=True, verbose_name="Место",
                                help_text="Место, в котором необходимо выполнять привычку")

    time = models.DateTimeField(verbose_name="Дата и время когда необходимо выполнять привычку")

    action = models.CharField(max_length=255, verbose_name="Привычка",
                              help_text="Действие, которое представляет собой привычка")

    pleasant_habits = models.ForeignKey(PleasantHabits, on_delete=models.CASCADE,
                                        verbose_name="Приятная привычка или вознаграждение",
                                        help_text="Укажите приятную привычку или вознаграждение")

    period_days = models.PositiveIntegerField(default=1, validators=[
        MinValueValidator(1, message="Периодичность в днях должна быть минимум 1 день"),
        MaxValueValidator(7, message="Периодичность в днях не может превышать 7 дней в неделю")
    ], help_text="Периодичность в днях (например, 1 = раз в неделю)")

    execution_time = models.PositiveSmallIntegerField(default=30, validators=[
        MinValueValidator(1, message="Время выполнения должно быть минимум 1 секунду"),
        MaxValueValidator(120, message="Время выполнения не может превышать 120 секунд (2 минуты)")
    ],
                                                      help_text="Время выполнения в секундах (макс. 120 сек)")

    publicity = models.BooleanField(default=False, verbose_name="Публичность",
                                    help_text="Признак публичности")

    def __str__(self):
        return f"Полезные привычки: {self.action}"

    class Meta:
        verbose_name = "Полезная привычка"
        verbose_name_plural = "Полезные привычки"
        ordering = ["action"]
