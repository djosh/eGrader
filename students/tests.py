from django.test import TestCase
from rest_framework.test import APIClient
from django.core.files.uploadedfile import SimpleUploadedFile
from schools.models import School
from accounts.models import User


class StudentsAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.school = School.objects.create(name='Import School', country='Narnia')
        self.admin = User.objects.create_user(username='admin2', password='pw', role='admin', school=self.school)

    def authenticate(self, user):
        resp = self.client.post('/api/auth/token/', {'username': user.username, 'password': 'pw'})
        token = resp.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_student_import_csv(self):
        self.authenticate(self.admin)
        csv_content = b'first_name,last_name,dob,student_id\nJohn,Doe,2010-01-01,STU001\n'
        upload = SimpleUploadedFile('students.csv', csv_content, content_type='text/csv')
        resp = self.client.post('/api/students/import/', {'file': upload}, format='multipart')
        self.assertEqual(resp.status_code, 201)
        self.assertIn('created', resp.data)
        self.assertEqual(len(resp.data['created']), 1)
