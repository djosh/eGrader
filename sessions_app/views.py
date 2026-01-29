from rest_framework import generics, permissions
from .models import SchoolSession
from .serializers import SchoolSessionSerializer


class SchoolSessionListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = SchoolSessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if getattr(user, 'school', None):
            return SchoolSession.objects.filter(school=user.school)
        return SchoolSession.objects.none()

    def perform_create(self, serializer):
        serializer.save(school=self.request.user.school)


class SchoolSessionRetrieveUpdateAPIView(generics.RetrieveUpdateAPIView):
    queryset = SchoolSession.objects.all()
    serializer_class = SchoolSessionSerializer
    permission_classes = [permissions.IsAuthenticated]
