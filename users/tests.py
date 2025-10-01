from django.test import TestCase
from rest_framework.test import APIClient
from .models import User


class UserAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        User.objects.create(name="Test User", email="test@example.com")

    def test_user_list(self):
        response = self.client.get("/api/users/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
