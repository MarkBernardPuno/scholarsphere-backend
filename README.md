# Scholar Sphere Backend (FastAPI + PostgreSQL)

This repository contains the Scholar Sphere backend API built with FastAPI and PostgreSQL.

## Project Structure

- `app/` - FastAPI app (routers, services, schemas, auth/security)
- `database/` - DB connection layer and SQL schema bootstrap
- `tests/` - backend tests
- `frontend/` - frontend workspace (not served by backend)
- `backend/` - archived legacy code (do not use)

---

## Prerequisites

- Python 3.11+
- PostgreSQL 15+ (if running locally without Docker)
- Docker + Docker Compose (recommended)

---

## Environment Variables

Create `.env` in project root:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/scholar_db
API_KEY=replace_with_a_secure_random_key
JWT_SECRET=replace_with_a_secure_jwt_secret
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60
DB_AUTO_CREATE=false
CORS_ALLOW_ORIGINS=http://localhost:3000,http://127.0.0.1:3000,http://localhost:5173,http://127.0.0.1:5173
```

Notes:
- `DATABASE_URL` is required.
- Set `DB_AUTO_CREATE=true` only for local bootstrap convenience.

---

## Run with Docker (Recommended)

```bash
docker-compose up --build
```

Services:
- API: `http://localhost:8000`
- PostgreSQL: `localhost:5432`

---

## Run Locally (Without Docker)

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
# source .venv/bin/activate

pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

---

## API Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## Authentication

### JWT-protected routes
Use bearer token from login:

```http
Authorization: Bearer <access_token>
```

### API key-protected integration routes
Use header:

```http
X-API-Key: <your_api_key>
```

---

## Main Endpoint Groups

- `/auth` - signup, login, current user
- `/users` - users and role management
- `/research` - research types, output types, authors, papers
- `/research-outputs` - publications
- `/research-evaluations` - evaluation workflow
- `/presentations` - presentation records
- `/lookups` - campuses, colleges, departments, school years, semesters
- `/integrations` - utility/integration endpoints

---

## Quick Smoke Test

Create account:

```bash
curl -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d "{\"full_name\":\"Test User\",\"email\":\"test@example.com\",\"password\":\"Pass123!\"}"
```

Login:

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"test@example.com\",\"password\":\"Pass123!\"}"
```

---

## Notes

- Schema source of truth: `database/schema.sql`
- If enabled, schema bootstrap runs from `database/schema.sql` on startup
- Pagination is available on list endpoints via `skip` and `limit`
