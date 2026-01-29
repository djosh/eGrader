from django.urls import path
from .views import StudentListCreateAPIView, StudentImportAPIView

urlpatterns = [
    path('students/', StudentListCreateAPIView.as_view(), name='student-list-create'),
    path('students/import/', StudentImportAPIView.as_view(), name='student-import'),
]
