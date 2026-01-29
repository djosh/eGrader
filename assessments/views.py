from rest_framework import generics, permissions
from .models import Assessment, Score
from .serializers import AssessmentSerializer, ScoreSerializer
from attendance.permissions import IsSchoolAdminOrTeacher


class AssessmentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Assessment.objects.all()
    serializer_class = AssessmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if getattr(user, 'school_id', None):
            return Assessment.objects.filter(school_id=user.school_id)
        return Assessment.objects.none()


class AssessmentRetrieveUpdateAPIView(generics.RetrieveUpdateAPIView):
    queryset = Assessment.objects.all()
    serializer_class = AssessmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if getattr(user, 'school_id', None):
            return Assessment.objects.filter(school_id=user.school_id)
        return Assessment.objects.none()


class ScoreListCreateAPIView(generics.ListCreateAPIView):
    queryset = Score.objects.all()
    serializer_class = ScoreSerializer
    permission_classes = [IsSchoolAdminOrTeacher]

    def get_queryset(self):
        user = self.request.user
        if getattr(user, 'school_id', None):
            return Score.objects.filter(assessment__school_id=user.school_id)
        return Score.objects.none()


class ScoreRetrieveUpdateAPIView(generics.RetrieveUpdateAPIView):
    queryset = Score.objects.all()
    serializer_class = ScoreSerializer
    permission_classes = [IsSchoolAdminOrTeacher]

    def get_queryset(self):
        user = self.request.user
        if getattr(user, 'school_id', None):
            return Score.objects.filter(assessment__school_id=user.school_id)
        return Score.objects.none()
