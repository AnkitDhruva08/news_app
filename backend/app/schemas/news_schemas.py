from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel

class NewsArticleResponse(BaseModel):
    title: str
    description: Optional[str]
    url: str
    published_at: datetime

class NewsResponse(BaseModel):
    date: Optional[date]
    total_time_taken: int
    articles: List[NewsArticleResponse]
