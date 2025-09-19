import logging
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.config.middleware import TimingMiddleware
from app.api import news_routes
from app.config.database import engine, Base
from app.config.settings import settings
from datetime import datetime, date

from dotenv import load_dotenv


load_dotenv()

# Database
from app.config.database import Base, engine

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# FastAPI instance
app = FastAPI(title="Backend")

# Add custom middleware
app.add_middleware(TimingMiddleware)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create all tables on startup
@app.on_event("startup")
def create_tables():
    print("📦 Initializing database tables...")
    Base.metadata.create_all(bind=engine)

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "total_time_taken": 0.0
        }
    )


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "message": "🚀 FastAPI backend is running",
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "total_time_taken": 0.0
    }


# Include routers
app.include_router(news_routes.router, prefix="/api", tags=["News"])