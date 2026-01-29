from django.urls import path
from .views import AttendanceListCreateAPIView, AttendanceBulkAPIView

urlpatterns = [
    path('attendance/', AttendanceListCreateAPIView.as_view(), name='attendance-list-create'),
    path('attendance/bulk/', AttendanceBulkAPIView.as_view(), name='attendance-bulk'),
]
