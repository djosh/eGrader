import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'egrader.settings')

app = Celery('egrader')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
