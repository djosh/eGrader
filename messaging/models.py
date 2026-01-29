from django.db import models

class MessageLog(models.Model):
    MESSAGE_TYPES = [('report','Report'),('notification','Notification'),('receipt','Receipt')]
    school = models.ForeignKey('schools.School', on_delete=models.CASCADE)
    to_parent = models.ForeignKey('accounts.User', null=True, blank=True, on_delete=models.SET_NULL)
    message_type = models.CharField(max_length=50, choices=MESSAGE_TYPES)
    content = models.TextField(blank=True)
    attachment = models.FileField(upload_to='messages/', null=True, blank=True)
    sent_at = models.DateTimeField(auto_now_add=True)
    dedup_key = models.CharField(max_length=128, null=True, blank=True, db_index=True)
    status = models.CharField(max_length=50, default='sent')

    class Meta:
        indexes = [models.Index(fields=['dedup_key'])]
