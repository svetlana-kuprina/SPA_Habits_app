from rest_framework import viewsets, request
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated

from habits.models import PleasantHabits, HealthyHabits
from habits.paginators import CustomPagination
from habits.serializers import PleasantHabitsSerializer, HealthyHabitsSerializer
from users.permissions import IsOwner


class PleasantHabitsViewSet(viewsets.ModelViewSet):
    """CRUD viewset"""

    queryset = PleasantHabits.objects.all()
    serializer_class = PleasantHabitsSerializer
    pagination_class = CustomPagination

    def get_queryset(self):
        return HealthyHabits.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        habits = serializer.save()
        habits.owner = self.request.user
        habits.save()

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticated()]
        return [IsAuthenticated(), IsOwner()]

class HealthyHabitsList(ListAPIView):
    queryset = HealthyHabits.objects.all()
    serializer_class = HealthyHabitsSerializer
    pagination_class = CustomPagination

    def get_queryset(self):
        return HealthyHabits.objects.filter(owner=self.request.user)


class HealthyHabitsDetail(ListAPIView):
    queryset = HealthyHabits.objects.all()
    serializer_class = HealthyHabitsSerializer
    permission_classes = (IsAuthenticated, IsOwner,)

class HealthyHabitsCreateView(CreateAPIView):
    queryset = HealthyHabits.objects.all()
    serializer_class = HealthyHabitsSerializer

    def perform_create(self, serializer):
        course = serializer.save()
        course.owner = self.request.user
        course.save()

class HealthyHabitsUpdateView(UpdateAPIView):
    queryset = HealthyHabits.objects.all()
    serializer_class = HealthyHabitsSerializer
    permission_classes = (IsAuthenticated, IsOwner)

    def perform_update(self, serializer):
        course = serializer.save()
        course.owner = self.request.user
        course.save()

class HealthyHabitsDeleteView(DestroyAPIView):
    queryset = HealthyHabits.objects.all()
    serializer_class = HealthyHabitsSerializer
    permission_classes = (IsAuthenticated, IsOwner)

class PublicHealthyHabitsList(ListAPIView):
    queryset = HealthyHabits.objects.filter(publicity=True)
    serializer_class = HealthyHabitsSerializer



