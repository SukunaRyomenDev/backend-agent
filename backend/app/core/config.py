from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Dashboard Administration API"
    api_v1_prefix: str = "/api/v1"
    database_url: str = "postgresql+psycopg://postgres@localhost:5432/portal-autama"
    db_schema: str = Field(default="portal-autama", pattern=r"^[a-zA-Z0-9_-]+$")
    cors_origins: str = "http://localhost:4201"
    jwt_secret: str = "change-this-development-secret"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 480

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def quoted_db_schema(self) -> str:
        return '"' + self.db_schema.replace('"', '""') + '"'


@lru_cache
def get_settings() -> Settings:
    return Settings()
