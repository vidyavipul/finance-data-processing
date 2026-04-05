from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Finance Data Processing API"
    app_version: str = "1.0.0"
    secret_key: str = "finance-data-processing-local-key-2026-04-05"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    database_url: str = "sqlite:///./finance.db"
    seed_admin_username: str = "admin"
    seed_admin_password: str = "admin123"
    seed_admin_full_name: str = "System Admin"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
