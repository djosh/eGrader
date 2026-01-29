from rest_framework import generics, permissions
from .serializers import RegisterSerializer, UserSerializer
from .models import User

from .serializers import JoinRequestSerializer
from .models import JoinRequest
from rest_framework.response import Response
from rest_framework import status


class JoinRequestCreateAPIView(generics.CreateAPIView):
    queryset = JoinRequest.objects.all()
    serializer_class = JoinRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class JoinRequestListAPIView(generics.ListAPIView):
    serializer_class = JoinRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # school admins can view requests for their school
        user = self.request.user
        if user.school:
            return JoinRequest.objects.filter(school=user.school)
        return JoinRequest.objects.none()


class JoinRequestHandleAPIView(generics.UpdateAPIView):
    queryset = JoinRequest.objects.all()
    serializer_class = JoinRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        action = request.data.get('action')
        if action not in ('accept','reject'):
            return Response({'detail':'invalid action'}, status=status.HTTP_400_BAD_REQUEST)
        instance.status = 'accepted' if action == 'accept' else 'rejected'
        instance.handled_by = request.user
        instance.save()
        return Response(self.get_serializer(instance).data)


class RegisterAPIView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
