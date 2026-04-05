# Finance Data Processing API

FastAPI backend for finance records, role-aware access control, and dashboard analytics.

This project was built specifically around the assignment requirements: user and role management, financial data CRUD, dashboard aggregations, backend access control, validation/error handling, and persistence.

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

## Environment Configuration

These values are already set in `.env.example` with working local defaults:

- `APP_NAME`
- `APP_VERSION`
- `SECRET_KEY`
- `ALGORITHM`
- `ACCESS_TOKEN_EXPIRE_MINUTES`
- `DATABASE_URL`
- `SEED_ADMIN_USERNAME`
- `SEED_ADMIN_PASSWORD`
- `SEED_ADMIN_FULL_NAME`

For local assessment, current defaults work out of the box after copying `.env.example` to `.env`.

## Default Admin Seed

The app seeds one admin user at startup if it does not exist:

- Username: loaded from `SEED_ADMIN_USERNAME` (default: `admin`)
- Password: loaded from `SEED_ADMIN_PASSWORD` (default: `admin123`)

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

## Assignment Requirement Coverage

1. User and Role Management:
Implemented in `app/api/users.py` and `app/models/user.py` with roles (`viewer`, `analyst`, `admin`) and active/inactive flags.

2. Financial Records Management:
Implemented in `app/api/financial_records.py` with create/read/update/delete plus filtering (`start_date`, `end_date`, `category`, `record_type`) and pagination (`limit`, `offset`).

3. Dashboard Summary APIs:
Implemented in `app/api/dashboard.py` and `app/services/dashboard.py` for totals, net balance, category totals, recent activity count, and monthly trend.

4. Access Control Logic:
Implemented via reusable dependency guards in `app/api/dependencies.py`; roles are enforced at endpoint level.

5. Validation and Error Handling:
Implemented using Pydantic schemas (`app/schemas`) and HTTP exceptions with explicit status codes for invalid credentials, forbidden actions, not-found resources, and conflicts.

6. Data Persistence:
Implemented via SQLAlchemy + SQLite (`finance.db`) with table creation on startup in `app/main.py`.

## Data and Validation Notes

- Request payloads and query params are validated with Pydantic.
- Typical status codes include `201`, `204`, `401`, `403`, `404`, and `409`.
- Storage uses SQLite (`finance.db`) for assignment simplicity.

## Assumptions and Tradeoffs

- This project focuses on backend architecture and access rules rather than multi-tenant scope.
- Records are global and not linked to owner accounts.
- Deletes are hard deletes.
- Local-first defaults are used so evaluators can run the system quickly without extra setup.

## Potential Extensions

- Refresh tokens and token rotation
- Test suite with pytest
- Alembic migrations
- Soft-delete and audit trail
- Rate limiting
