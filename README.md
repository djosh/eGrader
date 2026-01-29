Egrader - minimal Django skeleton for school management

Setup (local):

1. Create virtualenv and install requirements

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run migrations and start server

```bash
python manage.py migrate
python manage.py runserver
```

3. Create a superuser

```bash
python manage.py createsuperuser
```

API documentation:

- Attendance endpoints: see `docs/attendance_api.md`
- Sessions endpoints: see `docs/sessions_api.md`
- Assessments endpoints: see `docs/assessments_api.md`
