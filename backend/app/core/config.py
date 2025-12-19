"""
Configuration settings for the backend application
Loads environment variables and provides application settings
"""

from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings from environment variables"""
    
    # Supabase
    SUPABASE_URL: str
    SUPABASE_SERVICE_KEY: str
    
    # OpenAI
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    
    # Anthropic (optional)
    ANTHROPIC_API_KEY: str = ""
    
    # Stripe
    STRIPE_SECRET_KEY: str
    STRIPE_WEBHOOK_SECRET: str
    
    # Application
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080  # 7 days
    
    # Rate Limiting
    MAX_UPLOADS_FREE: int = 3
    MAX_UPLOADS_PRO: int = 999999
    UPLOAD_RESET_DAYS: int = 7
    
    # File Processing
    MAX_FILE_SIZE_MB: int = 50
    ALLOWED_FILE_TYPES: str = "application/pdf"
    TEMP_UPLOAD_DIR: str = "./temp_uploads"
    
    # AI Processing
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    MAX_QUESTIONS_PER_CHAPTER: int = 50
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = True
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Parse CORS_ORIGINS if it's a string
        if isinstance(self.CORS_ORIGINS, str):
            self.CORS_ORIGINS = [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
        
        # Create temp upload directory if it doesn't exist
        os.makedirs(self.TEMP_UPLOAD_DIR, exist_ok=True)


# Initialize settings
settings = Settings()
