from celery import shared_task
import requests
from django.utils import timezone

from config.settings import TELEGRAM_BOT_TOKEN
from habits.models import HealthyHabits


@shared_task
def telegramm_habits_task():
    threshold = timezone.now()

    habits = HealthyHabits.objects.filter(time__gt=threshold).all()

    for habit in habits:
        params = {
            "text": f"У вас {habit.action} время выполнения {habit.time}",
            "chat_id": habit.owner.tg_id,
        }

        requests.get(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", params=params)

