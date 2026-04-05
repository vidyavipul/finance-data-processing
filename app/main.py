from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.api import auth, dashboard, financial_records, users
from app.core.config import settings
from app.core.security import get_password_hash
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.enums import UserRole
from app.models.user import User


app = FastAPI(title=settings.app_name, version=settings.app_version)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)

    # Seed a default admin user for easier local setup.
    db: Session = SessionLocal()
    try:
        existing_admin = db.query(User).filter(User.username == settings.seed_admin_username).first()
        if not existing_admin:
            db.add(
                User(
                    username=settings.seed_admin_username,
                    full_name=settings.seed_admin_full_name,
                    hashed_password=get_password_hash(settings.seed_admin_password),
                    role=UserRole.ADMIN,
                    is_active=True,
                )
            )
            db.commit()
    finally:
        db.close()


@app.get("/health")
def health() -> JSONResponse:
    return JSONResponse(content={"status": "ok"})


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(financial_records.router)
app.include_router(dashboard.router)
