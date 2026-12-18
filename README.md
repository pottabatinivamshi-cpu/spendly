# Spendly

Spendly is a personal expense tracker built with Django and SQLite. It stores expenses by user and shows a spending total, recent activity, and a full expense history. Each record stores a title, amount, category, date, and optional notes.

## Local development

From the repository root with Python 3.10 or newer:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'Django>=5.2.8,<5.3' 'django-crispy-forms>=2.4,<3' 'crispy-bootstrap5>=2025.6,<2027'
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver 127.0.0.1:8002
```

Open `http://127.0.0.1:8002/`. To create a local account for the Django admin, run `.venv/bin/python manage.py createsuperuser` and sign in at `/admin/`.

## Project status

The dashboard and expense history display records for the signed-in user. The main login and add-expense forms currently fail on submission. For local development, sign in through Django admin to open the dashboard and expense history.
