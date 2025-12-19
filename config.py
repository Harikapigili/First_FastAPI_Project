from pydantic_settings import BaseSettings
from functools import lru_cache
class Settings(BaseSettings):
    #Application settings loaded from env file and uses pydantic for validation and type checking
    DATABASE_URL:str
    SECRET_KEY:str
    DEBUG:bool=False
    
    class Config:
        env_file=".env"
        case_sensitive=True
@lru_cache()
def get_settings():
    #lru_cache used to avoid reading .env file repeatedly and ensures we create only one instance
    return Settings()

    