from celery import Celery
from celery.schedules import crontab
import os
import requests
from datetime import datetime
from app.config.database import SessionLocal, Base, engine
from app.models.news_models import News
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

celery_app = Celery('news_tasks', broker='redis://localhost:6379/0')

# Create tables if not exist
Base.metadata.create_all(bind=engine)

@celery_app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    # Executes every minute
    sender.add_periodic_task(
        crontab(minute="*"),
        fetch_and_store_news.s(),
        name="Fetch news every minute"
    )

@celery_app.task
def fetch_and_store_news():
    try:
        url = f'https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}'
        response = requests.get(url)
        data = response.json()

        if data.get("status") != "ok":
            print("News API error:", data)
            return

        session = SessionLocal()
        for article in data.get("articles", []):
            news_item = News(
                title=article.get("title"),
                description=article.get("description"),
                url=article.get("url"),
                published_at=datetime.strptime(article.get("publishedAt"), "%Y-%m-%dT%H:%M:%SZ")
            )
            session.add(news_item)
        session.commit()
        session.close()
        print("News fetched and stored successfully.")
    except Exception as e:
        print("Error in Celery task:", e)
