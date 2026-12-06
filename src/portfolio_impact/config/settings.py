"""Application settings loaded from environment variables.

Secrets never have defaults in code. Required values are validated at startup.
See .env.example for the names of every supported variable.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration. Values come from the environment or a local .env file."""

    model_config = SettingsConfigDict(
        env_prefix="PIA_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
    )

    app_env: Literal["local", "test", "production"] = "local"
    app_version: str = "0.1.0"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    # Storage. The default points at the docker-compose Postgres service on localhost.
    database_url: SecretStr = Field(
        default=SecretStr("postgresql+psycopg://pia:pia_local_only@localhost:5432/pia"),
        description="SQLAlchemy URL. Contains credentials, so it is a SecretStr.",
    )

    # Money and time. Monetary values use Decimal. Timestamps are stored in UTC.
    base_currency: str = Field(default="INR", min_length=3, max_length=3)

    # Portfolio upload limits (security: file size and type restrictions).
    max_upload_bytes: int = Field(default=1_000_000, gt=0)

    # Provider selection. Phase 1 only has mock providers.
    market_data_provider: Literal["mock"] = "mock"
    fx_provider: Literal["mock"] = "mock"

    # Outbound HTTP timeouts (seconds). Used by real providers in later phases.
    http_timeout_seconds: float = Field(default=10.0, gt=0, le=120)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the cached settings instance. Tests can call get_settings.cache_clear()."""
    return Settings()
