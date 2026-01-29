from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import AttendanceRecord
from .serializers import AttendanceRecordSerializer, BulkAttendanceSerializer
from .permissions import IsSchoolAdminOrTeacher


class AttendanceListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = AttendanceRecordSerializer
    permission_classes = [IsSchoolAdminOrTeacher]

    def get_queryset(self):
        user = self.request.user
        if getattr(user, 'school', None):
            return AttendanceRecord.objects.filter(student__school=user.school)
        return AttendanceRecord.objects.none()

    def perform_create(self, serializer):
        serializer.save(recorded_by=self.request.user)


class AttendanceBulkAPIView(APIView):
    permission_classes = [IsSchoolAdminOrTeacher]

    def post(self, request):
        serializer = BulkAttendanceSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        created = []
        for rec in serializer.validated_data['records']:
            ar = AttendanceRecord.objects.create(
                student_id=rec['student'].id if hasattr(rec['student'], 'id') else rec['student'],
                date=rec['date'],
                session_id=rec.get('session'),
                status=rec['status'],
                check_in=rec.get('check_in'),
                check_out=rec.get('check_out'),
                recorded_by=request.user,
            )
            created.append(ar.id)

        return Response({'created': created}, status=status.HTTP_201_CREATED)
