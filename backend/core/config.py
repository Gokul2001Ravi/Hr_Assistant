# backend/core/config.py

from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

class Settings:
    PROJECT_NAME: str = os.getenv("APP_NAME", "HR Assistant Chatbot")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    
    # You can later add more (like database URL, vector paths, etc.)
    DATA_PATH: str = os.path.join("backend", "data", "employees.csv")

settings = Settings()
