from django.urls import path, include
from .views import RegisterAPIView, JoinRequestCreateAPIView, JoinRequestListAPIView, JoinRequestHandleAPIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('auth/register/', RegisterAPIView.as_view(), name='auth-register'),
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('join-requests/', include([  # join request endpoints
        path('', JoinRequestCreateAPIView.as_view(), name='join-request-create'),
        path('school/', JoinRequestListAPIView.as_view(), name='join-request-list'),
        path('<int:pk>/handle/', JoinRequestHandleAPIView.as_view(), name='join-request-handle'),
    ])),
]
