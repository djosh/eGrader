from django.urls import path
from .views import SchoolCreateAPIView

urlpatterns = [
    path('schools/', SchoolCreateAPIView.as_view(), name='school-create'),
]
