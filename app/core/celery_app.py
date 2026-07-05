from celery import Celery
from app.core.config import settings

celery = Celery(
    "csv_import_service",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Kolkata",
    enable_utc=True,
)


celery.autodiscover_tasks(['app.tasks'])