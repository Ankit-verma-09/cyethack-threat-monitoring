# Threat Monitor

## Project overview

A small Django REST Framework project that exposes APIs for creating and listing security-related events and alerts. JWT authentication (via Simple JWT) protects API endpoints; the project also provides Swagger UI (via `drf-yasg`) and ReDoc for API documentation.

## Setup instructions

1. ## clone the project from git-hub repo
2. Create and activate a virtual environment:
   - python -m venv venv
   - On Windows: `venv\Scripts\activate`
3. Install dependencies:
   - `pip install -r requirements.txt` (if you have one) or at minimum:
     - `pip install django djangorestframework django-filter djangorestframework-simplejwt drf-yasg`
4. Apply migrations:
   - `python manage.py migrate`
5. Create a superuser:
   - `python manage.py createsuperuser`
6. Run the dev server:
   - `python manage.py runserver`
7. Open:
   - Swagger UI: `http://127.0.0.1:8000/`
   - ReDoc: `http://127.0.0.1:8000/redoc/`

## API endpoints

- `GET /admin/` — Django admin (requires superuser login)
- `POST /api/token/` — Obtain JWT tokens (body: `{ "username": "<user>", "password": "<pass>" }`) — returns `access` and `refresh` tokens
- `GET, POST /api/events/` — List events (GET) and create event (POST). Protected: requires `Authorization: Bearer <ACCESS_TOKEN>`
- `GET /api/alerts/` and `PATCH /api/alerts/<id>/` — List alerts and update a specific alert (as implemented in `alerts.urls`). Protected: requires JWT
- `GET /` — Swagger UI (use **Authorize** → `Bearer <ACCESS_TOKEN>` to authenticate)
- `GET /redoc/` — ReDoc documentation

## Example: using the API with curl

1. Get token:

```
curl -X POST -H "Content-Type: application/json" -d '{"username":"admin","password":"password"}' http://127.0.0.1:8000/api/token/
```

2. Use token for a request:

```
curl -H "Authorization: Bearer <ACCESS_TOKEN>" http://127.0.0.1:8000/api/events/
```

## Assumptions made

- Endpoints are protected by JWT (`rest_framework_simplejwt`) as set in `REST_FRAMEWORK` settings.
- Swagger UI is provided by `drf-yasg` and configured to accept `Bearer` tokens (see `SWAGGER_SETTINGS`).
- Database is SQLite for development (`db.sqlite3`).
- This README does not cover production hardening (allowed hosts, secure secret management, HTTPS, static file hosting).

---
