import requests
import logging
from datetime import datetime
from sqlalchemy.orm import Session
from backend.app.celery_app import celery_app
from app.config.database import SessionLocal
from app.models.news_models import NewsArticle
from app.config.settings import settings

# Configure logging
logger = logging.getLogger(__name__)
logger.setLevel(getattr(logging, settings.LOG_LEVEL.upper(), logging.DEBUG))

@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def fetch_and_store_news(self):
    """
    Celery task to fetch news from NewsAPI and store in PostgreSQL.
    Retries up to 3 times if API request fails.
    Includes detailed debug logging.
    """
    logger.info("=== Starting news fetch task ===")

    db: Session = SessionLocal()
    try:
        # Prepare API request
        url = settings.NEWS_API_URL
        params = {
            'apiKey': settings.NEWS_API_KEY,
            'country': 'us',
            'pageSize': 20
        }
        logger.debug(f"Requesting NewsAPI: {url} with params: {params}")

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        logger.debug("NewsAPI request successful")

        articles = response.json().get('articles', [])
        logger.debug(f"Number of articles received from API: {len(articles)}")

        if not articles:
            logger.warning("No articles returned by API")
            return

        stored_count = 0
        skipped_count = 0

        for idx, article_data in enumerate(articles, start=1):
            try:
                logger.debug(f"Processing article {idx}: {article_data.get('title')}")

                # Skip duplicates
                existing = db.query(NewsArticle).filter(
                    NewsArticle.url == article_data.get('url')
                ).first()
                if existing:
                    logger.debug(f"Duplicate article found, skipping: {article_data.get('url')}")
                    skipped_count += 1
                    continue

                # Parse published date
                published_at_str = article_data.get('publishedAt')
                published_at = (
                    datetime.fromisoformat(published_at_str.replace('Z', '+00:00'))
                    if published_at_str else datetime.utcnow()
                )
                logger.debug(f"Parsed published_at: {published_at}")

                # Create new article
                article = NewsArticle(
                    title=article_data.get('title', '')[:500],
                    description=article_data.get('description', ''),
                    content=article_data.get('content', ''),
                    url=article_data.get('url', ''),
                    url_to_image=article_data.get('urlToImage', ''),
                    published_at=published_at,
                    source_name=article_data.get('source', {}).get('name', ''),
                    author=article_data.get('author', '')
                )

                db.add(article)
                stored_count += 1
                logger.debug(f"Article added to session: {article.title}")

            except Exception as e:
                logger.error(f"Error processing article {article_data.get('title')}: {e}")
                continue

        db.commit()
        logger.info(f"=== Task completed: Stored {stored_count} new articles, skipped {skipped_count} ===")

    except requests.exceptions.RequestException as e:
        logger.error(f"News API request failed: {e}")
        db.rollback()
        raise self.retry(exc=e)

    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        db.rollback()
        raise

    finally:
        db.close()
        logger.debug("Database session closed")
