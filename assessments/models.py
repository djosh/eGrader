from django.db import models

class Assessment(models.Model):
    TYPES = [('test','Test'),('homework','Homework'),('project','Project'),('classwork','Classwork')]
    school = models.ForeignKey('schools.School', on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    assessment_type = models.CharField(max_length=50, choices=TYPES)
    date = models.DateField()
    max_score = models.DecimalField(max_digits=6, decimal_places=2, default=100)

class Score(models.Model):
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    assessment = models.ForeignKey('assessments.Assessment', on_delete=models.CASCADE)
    teacher = models.ForeignKey('accounts.User', null=True, blank=True, on_delete=models.SET_NULL)
    score = models.DecimalField(max_digits=6, decimal_places=2)
    weight_percent = models.DecimalField(max_digits=5, decimal_places=2, default=100)
    recorded_at = models.DateTimeField(auto_now_add=True)
