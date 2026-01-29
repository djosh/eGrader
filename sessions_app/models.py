from django.db import models

class SchoolSession(models.Model):
    school = models.ForeignKey('schools.School', on_delete=models.CASCADE, related_name='sessions')
    name = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField()
    holidays = models.JSONField(default=list, blank=True)

    class Meta:
        unique_together = ('school','name')

    def __str__(self):
        return f"{self.school.name} - {self.name}"
