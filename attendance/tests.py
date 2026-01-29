from django.test import TestCase
from rest_framework.test import APIClient
from schools.models import School
from students.models import Student
from accounts.models import User


class AttendancePermissionTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.school = School.objects.create(name='Perm School', country='Utopia')
        self.other_school = School.objects.create(name='Other School', country='Elsewhere')

        # users
        self.admin = User.objects.create_user(username='adm', password='pw', role='admin', school=self.school)
        self.teacher = User.objects.create_user(username='teach', password='pw', role='teacher', school=self.school)
        self.staff = User.objects.create_user(username='staff', password='pw', role='staff', school=self.school)
        self.other_user = User.objects.create_user(username='other', password='pw', role='teacher', school=self.other_school)

        # students
        self.student = Student.objects.create(first_name='Alice', last_name='A', student_id='S1', school=self.school)
        self.other_student = Student.objects.create(first_name='Bob', last_name='B', student_id='S2', school=self.other_school)

    def auth(self, user):
        resp = self.client.post('/api/auth/token/', {'username': user.username, 'password': 'pw'})
        token = resp.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_admin_can_create_attendance(self):
        self.auth(self.admin)
        resp = self.client.post('/api/attendance/', {'student': self.student.id, 'date': '2024-01-01', 'status': 'present'}, format='json')
        self.assertEqual(resp.status_code, 201)

    def test_teacher_can_create_attendance(self):
        self.auth(self.teacher)
        resp = self.client.post('/api/attendance/', {'student': self.student.id, 'date': '2024-01-02', 'status': 'present'}, format='json')
        self.assertEqual(resp.status_code, 201)

    def test_staff_cannot_create_attendance(self):
        self.auth(self.staff)
        resp = self.client.post('/api/attendance/', {'student': self.student.id, 'date': '2024-01-03', 'status': 'present'}, format='json')
        self.assertEqual(resp.status_code, 403)

    def test_cannot_create_for_other_school_student(self):
        self.auth(self.teacher)
        resp = self.client.post('/api/attendance/', {'student': self.other_student.id, 'date': '2024-01-04', 'status': 'present'}, format='json')
        self.assertEqual(resp.status_code, 403)

    def test_bulk_create_admin_ok_but_staff_forbidden(self):
        payload = {'records': [
            {'student': self.student.id, 'date': '2024-01-05', 'status': 'present'},
            {'student': self.student.id, 'date': '2024-01-06', 'status': 'absent'},
        ]}

        self.auth(self.admin)
        resp = self.client.post('/api/attendance/bulk/', payload, format='json')
        self.assertEqual(resp.status_code, 201)

        self.auth(self.staff)
        resp = self.client.post('/api/attendance/bulk/', payload, format='json')
        self.assertEqual(resp.status_code, 403)
