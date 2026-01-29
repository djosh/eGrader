Assessments API — recording tests, scores and report weights

Overview

- Base path: `/api/assessments/`
- Purpose: create assessments (tests, homework, projects) and record `Score` entries per student.
- Auth: JWT required. Teachers record scores; admins configure grading schemes.

Models recap

- `Assessment` fields: `school`, `name`, `assessment_type` (test/homework/project/classwork), `date`, `max_score`.
- `Score` fields: `student`, `assessment`, `teacher`, `score`, `weight_percent`, `recorded_at`.

Endpoints

1. Create assessment

- Method: POST
- URL: `/api/assessments/`
- Payload:
  {
  "name": "Math Test 1",
  "assessment_type": "test",
  "date": "YYYY-MM-DD",
  "max_score": 100
  }
- Permission: teachers authenticated; `school` taken from request user's school for created assessment.

2. Record score

- Method: POST
- URL: `/api/assessments/{assessment_id}/scores/` or `/api/scores/`
- Payload:
  {
  "student": <student_id>,
  "score": 85.5,
  "weight_percent": 100
  }
- Response: 201 Created
- Permission: teacher role; ensure student belongs to same school.

3. Configure report weights and include/exclude

- This is an admin operation: create or update weight percentages per assessment type or per assessment. Implement via `GradingScheme` or similar.

Notes

- `weight_percent` on `Score` allows flexible inclusion when computing report cards; store teacher-defined splits and validate totals when generating reports.
- Bulk score import can use CSV + Celery task for larger classes.
- Provide endpoints to compute aggregated results and generate PDF report cards (see messaging/pdf tasks).

Example — record a score

```bash
curl -X POST https://example.com/api/assessments/1/scores/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"student": 42, "score": 78.5, "weight_percent": 50}'
```
