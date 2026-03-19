from typing import List

class Settings:
    PROJECT_NAME = "生字學習系統"
    CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

settings = Settings()
