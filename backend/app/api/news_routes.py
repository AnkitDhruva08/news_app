from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.services.news_services import fetch_news
from typing import Optional
from datetime import date

router = APIRouter()

@router.get("/news")
async def get_news( date_filter: Optional[date] = Query(None, alias="date"), db: Session = Depends(get_db)):
    try:
        result = await fetch_news(db, date_filter) 
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

