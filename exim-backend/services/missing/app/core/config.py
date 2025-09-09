from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "missing-platform"
    ENV: str = "dev"
    DEBUG: bool = True
    SECRET_KEY: str = "dev-secret"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 43200

    POSTGRES_USER: str = "missing"
    POSTGRES_PASSWORD: str = "missing"
    POSTGRES_DB: str = "missing"
    POSTGRES_HOST: str = "db"
    POSTGRES_PORT: int = 5432
    DATABASE_URL: str = "postgresql+asyncpg://missing:missing@db:5432/missing"

    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0

    OTP_TTL_SECONDS: int = 300
    OTP_DIGITS: int = 6

    class Config:
        env_file = ".env"

settings = Settings()
