"""Application configuration."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # API Settings
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_prefix: str = "/api/v1"
    debug: bool = True

    # Database
    database_url: str = "postgresql://lol_user:lol_password@localhost:5432/league_stats"

    # Redis
    redis_url: str = "redis://localhost:6379/0"
    redis_cache_ttl: int = 300  # 5 minutes

    # Riot API
    riot_api_key: str = ""
    riot_api_base_url: str = "https://americas.api.riotgames.com"
    riot_api_rate_limit: int = 100  # requests per 2 minutes

    # Data Collection
    collection_interval_minutes: int = 10
    max_matches_per_player: int = 20

    # CORS
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]

    # Application
    app_name: str = "League Stats API"
    app_version: str = "0.1.0"


settings = Settings()
