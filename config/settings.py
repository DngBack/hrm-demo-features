"""Application settings and configuration."""

import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""
    
    # LiteLLM Configuration
    LITELLM_API_BASE: str = os.getenv("LITELLM_API_BASE", "")
    LITELLM_API_KEY: str = os.getenv("LITELLM_API_KEY", "")
    LITELLM_MODEL: str = os.getenv("LITELLM_MODEL", "gpt-3.5-turbo")
    LITELLM_TEMPERATURE: Optional[float] = float(os.getenv("LITELLM_TEMPERATURE")) if os.getenv("LITELLM_TEMPERATURE") else None
    
    # Application Configuration
    PROJECT_NAME: str = "CV Extraction Demo"
    VERSION: str = "0.1.0"
    
    # File Upload Configuration
    MAX_FILE_SIZE_MB: int = 10
    ALLOWED_EXTENSIONS: set = {".pdf", ".docx", ".txt", ".doc"}
    
    @classmethod
    def validate(cls) -> bool:
        """Validate that required settings are present."""
        if not cls.LITELLM_API_BASE:
            raise ValueError("LITELLM_API_BASE is not set")
        if not cls.LITELLM_API_KEY:
            raise ValueError("LITELLM_API_KEY is not set")
        return True


# Create global settings instance
settings = Settings()
