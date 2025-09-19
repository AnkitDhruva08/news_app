import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost:5432/news_db")
    NEWS_API_KEY = os.getenv("NEWS_API_KEY")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    NEWS_API_URL = "https://newsapi.org/v2/top-headlines"
    NEWS_API_KEY = os.getenv("NEWS_API_KEY")


settings = Settings()

# 👇 must be at module level, after settings is created
log_level = settings.LOG_LEVEL
