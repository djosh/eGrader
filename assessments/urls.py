from django.urls import path
from . import views

urlpatterns = [
    path('assessments/', views.AssessmentListCreateAPIView.as_view(), name='assessments-list'),
    path('assessments/<int:pk>/', views.AssessmentRetrieveUpdateAPIView.as_view(), name='assessments-detail'),
    path('scores/', views.ScoreListCreateAPIView.as_view(), name='scores-list'),
    path('scores/<int:pk>/', views.ScoreRetrieveUpdateAPIView.as_view(), name='scores-detail'),
]
