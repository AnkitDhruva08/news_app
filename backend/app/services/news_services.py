from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import cast, Date
from app.models.news_models import News
from typing import Optional
from datetime import date
import time

async def news_services(db: Session, date_filter: Optional[date] = None):
    start_time = time.time()
    
    try:
        query = db.query(News)

        # Filter by date if provided
        if date_filter:
            query = query.filter(cast(News.published_at, Date) == date_filter)

        articles = query.order_by(News.published_at.desc()).all()
        total_time_taken = round(time.time() - start_time, 4)

        if not articles:
            return {
                "date": str(date_filter) if date_filter else None,
                "total_count": 0,
                "articles": [],
                "total_time_taken": total_time_taken,
                "message": "No articles found for the given date."
            }

        results = [
            {
                "id": a.id,
                "title": a.title,
                "description": a.description,
                "url": a.url,
                "publishedAt": a.published_at,
                "sourceName": getattr(a, "source_name", "Unknown"),
                "category": getattr(a, "category", "General"),
                "imageUrl": getattr(a, "image_url", None),
                "content": getattr(a, "content", None)
            }
            for a in articles
            if a.title and a.url  
        ]

        return {
            "date": str(date_filter) if date_filter else None,
            "total_count": len(results),
            "articles": results,
            "total_time_taken": total_time_taken
        }

    except SQLAlchemyError as e:
        return {
            "date": str(date_filter) if date_filter else None,
            "total_count": 0,
            "articles": [],
            "total_time_taken": round(time.time() - start_time, 4),
            "error": str(e)
        }
