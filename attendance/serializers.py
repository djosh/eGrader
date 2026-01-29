from rest_framework import serializers
from .models import AttendanceRecord
from students.models import Student
from sessions_app.models import SchoolSession


class AttendanceRecordSerializer(serializers.ModelSerializer):
    student = serializers.PrimaryKeyRelatedField(queryset=Student.objects.all())
    session = serializers.PrimaryKeyRelatedField(queryset=SchoolSession.objects.all(), allow_null=True, required=False)

    class Meta:
        model = AttendanceRecord
        fields = ['id', 'student', 'date', 'session', 'status', 'check_in', 'check_out', 'recorded_by']
        read_only_fields = ['recorded_by']


class BulkAttendanceSerializer(serializers.Serializer):
    records = AttendanceRecordSerializer(many=True)
