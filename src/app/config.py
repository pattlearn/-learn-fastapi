from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# config.py is in src/app --> parents[2]
PROJECT_ROOT = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=PROJECT_ROOT / ".env")
    
    db_path: Path = PROJECT_ROOT / "src" / "database" / "db.sqlite"
    
    @field_validator("db_path")
    @classmethod
    def make_absolute(cls, v: Path) -> Path:
        return v if v.is_absolute() else PROJECT_ROOT / v
    

settings = Settings()