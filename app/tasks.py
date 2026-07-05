from app.core.celery_app import celery
from app.services.csv_service import import_csv


@celery.task(name="process_csv")
def process_csv(upload_id: int, file_path: str):
    import_csv(upload_id, file_path)