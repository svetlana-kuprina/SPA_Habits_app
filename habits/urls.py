from django.urls import path
from rest_framework.routers import SimpleRouter

from habits.apps import HabitsConfig
from habits.views import PleasantHabitsViewSet, HealthyHabitsList, HealthyHabitsCreateView, HealthyHabitsDetail, \
    HealthyHabitsUpdateView, HealthyHabitsDeleteView, PublicHealthyHabitsList

app_name = HabitsConfig.name

router = SimpleRouter()
router.register("pl_habits", PleasantHabitsViewSet, basename="pl_habits")

urlpatterns = [
    path("heal_habits/", HealthyHabitsList.as_view(), name="heal_habits_list"),
    path("heal_habits/<int:pk>/", HealthyHabitsDetail.as_view(), name="heal_habits_detail"),
    path("heal_habits/create/", HealthyHabitsCreateView.as_view(), name="heal_habits_create"),
    path("heal_habits/<int:pk>/update", HealthyHabitsUpdateView.as_view(), name="heal_habits_update"),
    path("heal_habits/<int:pk>/delete", HealthyHabitsDeleteView.as_view(), name="heal_habits_delete"),
    path("heal_habits/public_list/", PublicHealthyHabitsList.as_view(), name="public_habits_list"),
]
urlpatterns += router.urls
