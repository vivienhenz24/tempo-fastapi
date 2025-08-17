from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    app_name: str = "Tempo FastAPI"
    debug: bool = True
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "tempo_fastapi_db"
    
    class Config:
        env_file = ".env"


settings = Settings()
