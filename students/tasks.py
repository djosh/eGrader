import csv
import os
from celery import shared_task
from django.conf import settings
from django.core.files.storage import default_storage

from .models import Student
from accounts.models import User


@shared_task
def import_students_from_csv(path, user_id):
    """Import students from a CSV file stored at `path` (relative to MEDIA_ROOT or storage path).
    Returns a summary dict with created ids and errors.
    """
    # Resolve full path
    try:
        if hasattr(default_storage, 'path'):
            full_path = default_storage.path(path)
        else:
            full_path = os.path.join(settings.MEDIA_ROOT, path)
    except Exception:
        full_path = os.path.join(settings.MEDIA_ROOT, path)

    created = []
    errors = []

    with open(full_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            try:
                user = User.objects.get(pk=user_id)
                student = Student.objects.create(
                    first_name=row.get('first_name') or row.get('firstname') or '',
                    last_name=row.get('last_name') or row.get('lastname') or '',
                    dob=row.get('dob') or None,
                    student_id=row.get('student_id') or row.get('id') or '',
                    school=user.school if hasattr(user, 'school') else None,
                )
                created.append(student.id)
            except Exception as exc:
                errors.append({'line': i, 'error': str(exc)})

    return {'created': created, 'errors': errors}
