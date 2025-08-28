from django.test import TestCase
from django.urls import reverse


class HomeViewTests(TestCase):
    def test_home_status_code(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_home_body(self):
        response = self.client.get(reverse('home'))
        self.assertIn(b"Hello CI/CD", response.content)
