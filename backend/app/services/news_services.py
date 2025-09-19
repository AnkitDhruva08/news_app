from sqlalchemy.orm import Session
from app.models.news_models import News
from typing import Optional
from datetime import date
import time
from sqlalchemy.exc import SQLAlchemyError

async def fetch_news(db: Session, date_filter: Optional[date] = None):
    start_time = time.time()
    print('start_time ==<<<>>', start_time)
    
    try:
        query = db.query(News)
        if date_filter:
            query = query.filter(News.published_at.cast("date") == date_filter)

        articles = query.order_by(News.published_at.desc()).all()
        # print('articles ==<<<>>', articles)
        total_time_taken = round(time.time() - start_time, 4)
        print('total_time_taken =<<<<>>', total_time_taken)

        results = [
            {
                "id": a.id,
                "title": a.title,
                "description": a.description,
                "url": a.url,
                "publishedAt": a.published_at,
                "sourceName": getattr(a, "source_name", "Unknown")
            }
            for a in articles
        ]

        return {
            "date": date_filter,
            "total_count": len(articles),
            "articles": results,
            "total_time_taken": total_time_taken
        }

    except SQLAlchemyError as e:
        
        return {
            "date": date_filter,
            "total_count": 0,
            "articles": [],
            "total_time_taken": round(time.time() - start_time, 4),
            "error": str(e)
        }
