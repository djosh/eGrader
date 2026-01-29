from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from django.conf import settings

from .models import Student
from .serializers import StudentSerializer, StudentImportSerializer
from .tasks import import_students_from_csv


class StudentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [permissions.IsAuthenticated]


class StudentImportAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, format=None):
        serializer = StudentImportSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        csv_file = serializer.validated_data['file']

        # save uploaded file to MEDIA_ROOT/uploads/
        upload_path = f'uploads/{csv_file.name}'
        saved_path = default_storage.save(upload_path, ContentFile(csv_file.read()))

        # enqueue Celery task to process the CSV
        task = import_students_from_csv.delay(saved_path, request.user.id)

        return Response({'task_id': task.id, 'status': 'started'}, status=status.HTTP_202_ACCEPTED)
