import os
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field

# Load environment variables from .env file
load_dotenv()

class Settings(BaseModel):
    PROJECT_NAME: str = "FastAPI LLM Backend"
    API_V1_STR: str = "/api/v1"
    
    # CORS Origins (parsed as a list)
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost",
        "http://localhost:8000",
        "http://localhost:3000",
    ]
    
    # LLM Settings
    GEMINI_API_KEY: str = Field(default_factory=lambda: os.getenv("GEMINI_API_KEY", ""))
    DEFAULT_LLM_MODEL: str = Field(default_factory=lambda: os.getenv("DEFAULT_LLM_MODEL", "gemini/gemini-1.5-flash"))

settings = Settings()
