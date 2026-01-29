from django.db import models

class Student(models.Model):
    first_name = models.CharField(max_length=128)
    last_name = models.CharField(max_length=128)
    dob = models.DateField(null=True, blank=True)
    student_id = models.CharField(max_length=64)
    school = models.ForeignKey('schools.School', on_delete=models.CASCADE, related_name='students')
    parents = models.ManyToManyField('accounts.User', related_name='children', blank=True)
    photo = models.ImageField(upload_to='students/photos/', null=True, blank=True)

    class Meta:
        unique_together = ('student_id','school')

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"
