# app/config.py
import os
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List

# Load environment variables from .env file
load_dotenv()

class ServerConfig(BaseModel):
    """
    Server configuration model.
    """
    PORT: int = int(os.getenv("PORT", 8080))
    MODE: str = os.getenv("MODE", "DEV")
    ALLOWED_ORIGINS: List[str] = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(',')

class GeminiConfig(BaseModel):
    """
    Gemini API configuration model.
    """
    API_KEY: str = os.getenv("GEMINI_API_KEY")
    FLASH_BIG: str = os.getenv("GEMINI_FLASH_BIG", "gemini-1.5-flash")
    FLASH_SMALL: str = os.getenv("GEMINI_FLASH_SMALL", "gemini-1.5-flash")
    BATCH_SIZE: int = int(os.getenv("GEMINI_BATCH_SIZE", 5))

class AppConfig(BaseModel):
    """
    Main application configuration model.
    """
    SERVER: ServerConfig = ServerConfig()
    GEMINI: GeminiConfig = GeminiConfig()
    FIREBASE_CREDENTIALS_PATH: str = os.getenv("FIREBASE_CREDENTIALS_PATH")

# Instantiate the configuration
config = AppConfig()
