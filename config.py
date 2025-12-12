from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database Configuration
    DB_USER: str = "teste"
    DB_PASSWORD: str = "teste123"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "crm"
    
    # JWT
    SECRET_KEY: str = "sua-chave-secreta-super-segura-aqui"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Application
    APP_NAME: str = "CRM API"
    DEBUG: bool = False
    
    class Config:
        env_file = ".env"
    
    @property
    def DATABASE_URL(self) -> str:
        """Constrói a URL do banco de dados a partir das variáveis de ambiente"""
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

settings = Settings()
