from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase

from habits.models import PleasantHabits, HealthyHabits
from users.models import CustomUser


class PleasantHabitsTest(APITestCase):

    def setUp(self):
        self.user = CustomUser.objects.create(username='test', email="test@test.ru", password='123')
        self.pleasant = PleasantHabits.objects.create(action="Пить кофе с конфеткой", habit_award=True, publicity=False,
                                                      owner=self.user)
        self.client.force_authenticate(user=self.user)

    def test_pleasant_habits_detail(self):
        url = reverse('habits:pl_habits-detail', kwargs={'pk': self.pleasant.pk})
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("action"), self.pleasant.action)

    def test_pleasant_habits_list(self):
        url = reverse('habits:pl_habits-list')
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_pleasant_habits_create(self):
        url = reverse('habits:pl_habits-list')
        data = {
            "action": "Пить кофе с конфеткой1",
            "habit_award": True,
            "publicity": False
        }
        response = self.client.post(url, data=data, content_type='application/json')
        data_r = response.json()
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(data_r.get("action"), "Пить кофе с конфеткой1")

    def test_pleasant_habits_update(self):
        url = reverse('habits:pl_habits-detail', kwargs={'pk': self.pleasant.pk})
        data = {
            "action": "Пить кофе с конфеткой123",
        }
        response = self.client.put(url, data=data, content_type='application/json')
        data_r = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data_r.get("action"), "Пить кофе с конфеткой123")

    def test_pleasant_habits_delete(self):
        url = reverse('habits:pl_habits-detail', kwargs={'pk': self.pleasant.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class HealthyHabitsTest(APITestCase):

    def setUp(self):
        self.user = CustomUser.objects.create(username='test', email="test@test.ru", password='123')
        self.pleasant = PleasantHabits.objects.create(action="Пить кофе с конфеткой", habit_award=True, publicity=False,
                                                      owner=self.user)
        self.healthy = HealthyHabits.objects.create(location="Дома", time="2027-12-12 11:44:59",
                                                    action="Делать уборку2", pleasant_habits=self.pleasant,
                                                    period_days=1,
                                                    execution_time=100, publicity=True, owner=self.user)
        self.client.force_authenticate(user=self.user)

    def test_healthy_habits_detail(self):
        url = reverse('habits:heal_habits_detail', kwargs={'pk': self.healthy.pk})
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("action"), self.healthy.action)

    def test_healthy_habits_list(self):
        url = reverse('habits:heal_habits_list')
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_healthy_habits_create(self):
        url = reverse('habits:heal_habits_create')
        data = {
            "location": "Дома1",
            "time": "2027-12-12 11:44:59",
            "action": "Делать уборку1",
            "pleasant_habits": 1,
            "period_days": 1,
            "execution_time": 100,
            "publicity": True
        }
        response = self.client.post(url, data=data, content_type='application/json')
        habit = HealthyHabits.objects.get(id=response.data['id'])
        self.assertEqual(habit.owner, self.user)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_healthy_habits_update(self):
        url = reverse('habits:heal_habits_update', kwargs={'pk': self.healthy.pk})
        data = {"action": "Делать уборку123", }
        response = self.client.patch(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("action"), "Делать уборку123")

    def test_healthy_habits_delete(self):
        url = reverse('habits:heal_habits_delete', kwargs={'pk': self.healthy.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
