Attendance API — endpoints, payloads, permissions

Overview

- Base path: `/api/attendance/`
- Auth: JWT Bearer token required for all endpoints (use `/api/auth/token/` to obtain). Include header: `Authorization: Bearer <access_token>`

Endpoints

1. List attendance

- Method: GET
- URL: `/api/attendance/`
- Query: optional filters (not yet implemented): `?student=<id>&?date=<YYYY-MM-DD>`
- Response: 200 OK — list of attendance records
- Permission: authenticated users. Records are scoped to the request user's school.

2. Create single attendance record

- Method: POST
- URL: `/api/attendance/`
- Payload (application/json):
  {
  "student": <student_id>,
  "date": "YYYY-MM-DD",
  "status": "present|absent|late",
  "check_in": "HH:MM:SS", # optional
  "check_out": "HH:MM:SS" # optional
  }
- Response: 201 Created with created record
- Permission: only users with role `admin` or `teacher` for the student's school. If the student belongs to another school, request is forbidden (403).

3. Bulk create attendance

- Method: POST
- URL: `/api/attendance/bulk/`
- Payload (application/json):
  {
  "records": [
  {"student": <student_id>, "date": "YYYY-MM-DD", "status": "present"},
  {"student": <student_id>, "date": "YYYY-MM-DD", "status": "absent"}
  ]
  }
- Response: 201 Created — {"created": [<id>, ...]}
- Permission: same as single-create (admin/teacher). All student IDs in the payload must belong to the request user's school, otherwise the request is rejected (403).

Errors

- 400 Bad Request — schema or validation errors
- 401 Unauthorized — missing/invalid JWT
- 403 Forbidden — insufficient role or cross-school student

Notes & Implementation details

- Permission enforcement is implemented by `attendance.permissions.IsSchoolAdminOrTeacher` which:
  - Allows safe methods for authenticated users.
  - Requires `role` to be `admin` or `teacher` for write methods.
  - Validates that student IDs in the request belong to the request user's school.
- Attendance model: `attendance.models.AttendanceRecord` (fields: `student`, `date`, `session`, `status`, `check_in`, `check_out`, `recorded_by`).
- Bulk endpoint expects full records array and creates entries in a loop; consider moving to a transaction or Celery task for very large imports.

Examples

CURL — create single attendance (teacher):

```bash
curl -X POST https://example.com/api/attendance/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"student": 123, "date": "2024-01-01", "status": "present"}'
```

CURL — bulk create:

```bash
curl -X POST https://example.com/api/attendance/bulk/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"records": [{"student": 123, "date": "2024-01-01", "status": "present"}]}'
```

Next improvements

- Add query filters (`student`, `date`, `session`) and pagination.
- Add serializers to return nested student info.
- Add tests covering edge cases and large-batch handling.
