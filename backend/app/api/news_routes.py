from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.services.news_services import news_services
from typing import Optional
from datetime import date

router = APIRouter()

@router.get("/news")
async def get_news( date_filter: Optional[date] = Query(None, alias="date"), db: Session = Depends(get_db)):
    """
    Fetch news articles from the database.
    Optional query param `date` filters articles by published date.
    """
    try:
        result = await news_services(db, date_filter)
        print('result ==<<>>', result)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch news: {str(e)}")
