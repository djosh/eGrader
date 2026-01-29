Sessions API — endpoints, payloads, permissions

Overview

- Base path: `/api/sessions/`
- Purpose: create and manage school sessions (term/year) with start/end dates and holidays.
- Auth: JWT required. Only school admins (and optionally teachers via role change) should create sessions.

Endpoints

1. List & create sessions

- Method: GET, POST
- URL: `/api/sessions/`
- GET Response: 200 — sessions for the request user's school
- POST Payload:
  {
  "name": "2024 Term 1",
  "start_date": "YYYY-MM-DD",
  "end_date": "YYYY-MM-DD",
  "holidays": ["YYYY-MM-DD", ...] # optional
  }
- POST Response: 201 Created with created session
- Permission: authenticated users; creation saved under the request user's `school`. Consider restricting to `admin` role.

2. Retrieve & update session

- Method: GET, PUT, PATCH
- URL: `/api/sessions/{id}/`
- Payload same as POST for update. Partial updates supported with PATCH.
- Permission: authenticated users; updates should typically be allowed to `admin` only.

Notes

- The `SchoolSession` model stores `holidays` as JSON array. Consider normalizing into a related `Holiday` model if you need metadata per holiday.
- Use `sessions_app.serializers.SchoolSessionSerializer` and views in `sessions_app.views`.

Examples

Create session (admin):

```bash
curl -X POST https://example.com/api/sessions/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "2024 Term 1", "start_date": "2024-01-10", "end_date": "2024-04-30"}'
```

Next improvements

- Add validation to prevent overlapping sessions for the same school.
- Add endpoints to calculate working days between dates respecting holidays.
