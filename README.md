# Finance Data Processing API

FastAPI backend for finance records, role-aware access control, and dashboard analytics.

## Highlights

- JWT-based authentication
- Role-based authorization (viewer, analyst, admin)
- Financial record CRUD with filtering and pagination
- Dashboard aggregates for totals, categories, and trends
- Input validation and consistent API error behavior
- SQLite persistence for easy local execution

## Stack

| Layer | Choice |
|---|---|
| Language | Python 3.10+ |
| API | FastAPI |
| ORM | SQLAlchemy 2.x |
| Validation | Pydantic v2 |
| Auth | JWT (`python-jose`) |
| Password Hashing | Passlib (`pbkdf2_sha256`) |
| Database | SQLite |

## Role Capabilities

| Action | Viewer | Analyst | Admin |
|---|:---:|:---:|:---:|
| Read records | Yes | Yes | Yes |
| Read dashboard summary | Yes | Yes | Yes |
| Create/update/delete records | No | No | Yes |
| Manage users | No | No | Yes |

## Architecture

```text
app/
  api/          # Route handlers and dependency wiring
  core/         # Settings and security helpers
  db/           # SQLAlchemy base and session factory
  models/       # ORM entities and enums
  schemas/      # Request/response contracts
  services/     # Aggregation/business logic
  main.py       # App bootstrap and router registration
```

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open API docs at http://127.0.0.1:8000/docs

## Default Admin Seed

The app seeds one admin user at startup if it does not exist:

- Username: admin
- Password: admin123

## Authentication Flow

1. Call `POST /auth/login` with username and password.
2. Use returned token in the header:

```text
Authorization: Bearer <token>
```

## Endpoints

### Health

- `GET /health`

### Authentication

- `POST /auth/login`

### Users

- `POST /users` (admin)
- `GET /users` (admin)
- `GET /users/me` (authenticated)
- `PATCH /users/{user_id}` (admin)
- `DELETE /users/{user_id}` (admin)

### Financial Records

- `POST /records` (admin)
- `GET /records` (viewer/analyst/admin)
- `GET /records/{record_id}` (viewer/analyst/admin)
- `PATCH /records/{record_id}` (admin)
- `DELETE /records/{record_id}` (admin)

Query parameters for `GET /records`:

- `start_date` (YYYY-MM-DD)
- `end_date` (YYYY-MM-DD)
- `category`
- `record_type` (`income` or `expense`)
- `limit` (default 50, max 500)
- `offset` (default 0)

### Dashboard

- `GET /dashboard/summary` (viewer/analyst/admin)

Returns:

- Total income
- Total expenses
- Net balance
- Category totals
- Recent activity count
- Monthly income/expense trend

## Data and Validation Notes

- Request payloads and query params are validated with Pydantic.
- Typical status codes include `201`, `204`, `401`, `403`, `404`, and `409`.
- Storage uses SQLite (`finance.db`) for assignment simplicity.

## Assumptions and Tradeoffs

- This project focuses on backend architecture and access rules rather than multi-tenant scope.
- Records are global and not linked to owner accounts.
- Deletes are hard deletes.

## Potential Extensions

- Refresh tokens and token rotation
- Test suite with pytest
- Alembic migrations
- Soft-delete and audit trail
- Rate limiting
