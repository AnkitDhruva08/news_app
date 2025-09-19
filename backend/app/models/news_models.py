from sqlalchemy import Column, Integer, String, Text, DateTime, Index, func

from sqlalchemy.sql import expression
from sqlalchemy.orm import declarative_base

Base = declarative_base()

from app.config.database import Base

class News(Base):
    __tablename__ = "news"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    url = Column(String)
    published_at = Column(DateTime(timezone=True), nullable=False, index=True)