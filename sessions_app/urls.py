from django.urls import path
from .views import SchoolSessionListCreateAPIView, SchoolSessionRetrieveUpdateAPIView

urlpatterns = [
    path('sessions/', SchoolSessionListCreateAPIView.as_view(), name='session-list-create'),
    path('sessions/<int:pk>/', SchoolSessionRetrieveUpdateAPIView.as_view(), name='session-detail'),
]
