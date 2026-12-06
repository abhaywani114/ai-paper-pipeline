import json
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///./paperpipeline.db"
    upload_dir: str = "./storage/uploads"
    cors_origins: str = "http://localhost:3000"

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def upload_path(self) -> Path:
        path = Path(self.upload_dir)
        if not path.is_absolute():
            path = Path(__file__).resolve().parents[1] / path
        path.mkdir(parents=True, exist_ok=True)
        return path

    @property
    def allowed_origins(self) -> list[str]:
        raw = self.cors_origins.strip()
        if raw.startswith("["):
            try:
                values = json.loads(raw)
                if isinstance(values, list):
                    return [str(value) for value in values]
            except json.JSONDecodeError:
                pass
        return [value.strip() for value in raw.split(",") if value.strip()]


settings = Settings()
