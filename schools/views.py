from rest_framework import generics, permissions
from .models import School
from .serializers import SchoolSerializer


class SchoolCreateAPIView(generics.CreateAPIView):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer
    permission_classes = [permissions.AllowAny]
