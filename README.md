# news_app
news_app



for run the app 
cd backend 

| Terminal | Command                                                                   |
| -------- | ------------------------------------------------------------------------- |
| 1        | `redis-server` or systemctl start redis                                   |
| 2        | `PYTHONPATH=. celery -A app.celery_app.celery_app worker --loglevel=INFO` |
| 3        | `PYTHONPATH=. celery -A app.celery_app.celery_app beat --loglevel=INFO`   |
| 4        | `uvicorn app.main:app --reload`                                           |

