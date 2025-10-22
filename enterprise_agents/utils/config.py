
from __future__ import annotations
from pydantic import BaseModel
from typing import Dict, Any, Optional
import yaml, os

class AppConfig(BaseModel):
    app_env: str = "dev"
    log_level: str = "INFO"
    model_backend: str = "local:mock"
    telemetry: bool = True

    @classmethod
    def from_yaml(cls, path: str) -> "AppConfig":
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        return cls(**data)

def load_config() -> AppConfig:
    path = os.getenv("APP_CONFIG", "config/app.yaml")
    if not os.path.exists(path):
        return AppConfig()
    return AppConfig.from_yaml(path)
