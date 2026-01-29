from django.test import TestCase
from rest_framework.test import APIClient
from django.urls import reverse
from .models import User, JoinRequest
from schools.models import School


class AccountsAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_register_and_token(self):
        resp = self.client.post('/api/auth/register/', {'username': 'u1', 'email': 'u1@example.com', 'password': 'pass1234'})
        self.assertEqual(resp.status_code, 201)
        # obtain token
        resp = self.client.post('/api/auth/token/', {'username': 'u1', 'password': 'pass1234'})
        self.assertEqual(resp.status_code, 200)
        self.assertIn('access', resp.data)

    def test_join_request_flow(self):
        school = School.objects.create(name='Test School', country='Wonderland')
        admin = User.objects.create_user(username='admin', password='pw', role='admin', school=school)
        user = User.objects.create_user(username='u2', password='pw')

        # user requests to join
        resp = self.client.post('/api/auth/token/', {'username': 'u2', 'password': 'pw'})
        token = resp.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        resp = self.client.post('/api/join-requests/', {'school': school.id})
        self.assertEqual(resp.status_code, 201)
        jr_id = resp.data['id']

        # admin lists and handles requests
        resp = self.client.post('/api/auth/token/', {'username': 'admin', 'password': 'pw'})
        admin_token = resp.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {admin_token}')
        resp = self.client.get('/api/join-requests/school/')
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(len(resp.data) >= 1)

        # handle accept
        resp = self.client.put(f'/api/join-requests/{jr_id}/handle/', {'action': 'accept'}, format='json')
        self.assertEqual(resp.status_code, 200)
        jr = JoinRequest.objects.get(pk=jr_id)
        self.assertEqual(jr.status, 'accepted')
