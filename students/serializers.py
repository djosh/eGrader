from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'dob', 'student_id', 'school', 'photo']


class StudentImportSerializer(serializers.Serializer):
    file = serializers.FileField()
