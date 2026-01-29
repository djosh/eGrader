from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from accounts.models import User
from schools.models import School
from assessments.models import Assessment, Score
from students.models import Student
import datetime


class AssessmentsAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.school = School.objects.create(name='Test School', country='TS')
        self.admin = User.objects.create_user(username='admin', password='pass', role='admin', school=self.school)
        self.teacher = User.objects.create_user(username='teacher', password='pass', role='teacher', school=self.school)
        self.student = Student.objects.create(first_name='Foo', last_name='Bar', student_id='S1', school=self.school)

    def test_teacher_can_create_assessment_and_score(self):
        self.client.force_authenticate(user=self.teacher)
        # create assessment
        res = self.client.post(reverse('assessments-list'), data={
            'name': 'Midterm', 'assessment_type': 'test', 'date': datetime.date.today(), 'max_score': '100'
        }, format='json')
        self.assertEqual(res.status_code, 201)
        assessment_id = res.data['id']

        # teacher create score
        res2 = self.client.post(reverse('scores-list'), data={
            'student': self.student.id, 'assessment': assessment_id, 'score': '88', 'weight_percent': '100'
        }, format='json')
        self.assertEqual(res2.status_code, 201)
        self.assertEqual(res2.data['teacher'], self.teacher.id)

    def test_non_teacher_cannot_create_score(self):
        # a parent (not admin/teacher) cannot create scores
        parent = User.objects.create_user(username='parent', password='pass', role='parent', school=self.school)
        self.client.force_authenticate(user=parent)
        asmt = Assessment.objects.create(school=self.school, name='Test', assessment_type='test', date=datetime.date.today())
        res = self.client.post(reverse('scores-list'), data={
            'student': self.student.id, 'assessment': asmt.id, 'score': '50', 'weight_percent': '100'
        }, format='json')
        self.assertEqual(res.status_code, 403)
