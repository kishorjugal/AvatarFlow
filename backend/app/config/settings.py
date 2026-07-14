from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="AvatarFlow")
    app_env: str = Field(default="development")
    debug: bool = Field(default=True)
    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8000)
    log_level: str = Field(default="INFO")
    secret_key: str = Field(default="change-me-in-production")

    cache_dir: str = Field(default="cache")
    output_dir: str = Field(default="output")
    temp_dir: str = Field(default="temp")
    assets_dir: str = Field(default="assets")
    prompts_dir: str = Field(default="prompts")
    plugins_dir: str = Field(default="plugins")

    rate_limit_enabled: bool = Field(default=False)
    rate_limit_per_minute: int = Field(default=60)
    allowed_origins: str = Field(default="*")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @property
    def is_development(self) -> bool:
        return self.app_env == "development"

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"

    @property
    def is_testing(self) -> bool:
        return self.app_env == "testing"

    @property
    def is_offline(self) -> bool:
        return self.app_env == "offline"


@lru_cache
def get_settings() -> Settings:
    return Settings()
