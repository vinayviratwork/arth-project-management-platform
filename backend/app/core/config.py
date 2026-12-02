"""Application configuration loaded from environment variables."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All application settings read from environment / .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@localhost:5432/arth"
    TEST_DATABASE_URL: str = "postgresql+asyncpg://postgres:password@localhost:5432/arth_test"

    # Security
    SECRET_KEY: str = "changeme-use-a-long-random-string-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

    # Application
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "INFO"

    # CORS — comma-separated list of allowed origins
    CORS_ALLOWED_ORIGINS: str = "http://localhost,http://localhost:5173,http://localhost:80"

    # Seeding
    SEED_DEMO_DATA: bool = False


settings = Settings()
