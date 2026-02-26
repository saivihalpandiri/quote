from pydantic import BaseModel, ConfigDict
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Solar Quote MS"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@db:5432/quote_db"
    SECRET_KEY: str = "super_secret_key_change_in_production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8 # 8 days
    
    model_config = ConfigDict(env_file=".env", extra="ignore")

settings = Settings()
