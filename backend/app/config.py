from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
PROJECT_ROOT = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="ANURADUB_", env_file=("../.env.development", ".env.development"), extra="ignore")
    env: str = "development"
    database_url: str = f"sqlite:///{PROJECT_ROOT / '.data' / 'anuradub.sqlite3'}"
    storage_root: Path = PROJECT_ROOT / ".data" / "media"
    max_upload_bytes: int = 2 * 1024 * 1024 * 1024
    allowed_origins: str = "http://127.0.0.1:5173,http://localhost:5173"
    log_level: str = "INFO"
    worker_poll_seconds: float = 1.0

    @property
    def origins(self) -> list[str]:
        return [v.strip() for v in self.allowed_origins.split(",") if v.strip()]

@lru_cache
def get_settings() -> Settings:
    return Settings()
