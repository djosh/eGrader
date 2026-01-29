from django.db import models

class AttendanceRecord(models.Model):
    STATUS_CHOICES = [('present','Present'),('absent','Absent'),('late','Late')]
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    date = models.DateField()
    session = models.ForeignKey('sessions_app.SchoolSession', null=True, blank=True, on_delete=models.SET_NULL)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    recorded_by = models.ForeignKey('accounts.User', null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        unique_together = ('student','date')
