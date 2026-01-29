from rest_framework.permissions import BasePermission, SAFE_METHODS
from students.models import Student


class IsSchoolAdminOrTeacher(BasePermission):
    """Allow read access to authenticated users; allow create/update only to school admins or teachers.

    For POST requests that include student IDs (single or bulk), verify each student belongs to the user's school.
    """

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        # allow safe methods to any authenticated user
        if request.method in SAFE_METHODS:
            return True

        # for write actions: require role admin or teacher
        if getattr(user, 'role', None) not in ('admin', 'teacher'):
            return False

        # Additional check for POST with payload containing student(s)
        data = request.data
        try:
            if isinstance(data, dict) and 'student' in data:
                student_id = data.get('student')
                student = Student.objects.filter(pk=student_id).first()
                return bool(student and student.school_id == getattr(user, 'school_id', None))

            if isinstance(data, dict) and 'records' in data:
                records = data.get('records') or []
                for rec in records:
                    sid = rec.get('student')
                    student = Student.objects.filter(pk=sid).first()
                    if not student or student.school_id != getattr(user, 'school_id', None):
                        return False
                return True
        except Exception:
            return False

        # default allow for other write actions if user role matches
        return True
