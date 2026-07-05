import csv
import os

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.logger import logger
from app.db.database import SessionLocal
from app.db.models import Upload, Employee
from app.utils.constants import (
    STATUS_PROCESSING,
    STATUS_COMPLETED,
    STATUS_FAILED,
)


def import_csv(upload_id: int, file_path: str):
    db: Session = SessionLocal()

    try:
        upload = db.query(Upload).filter(Upload.id == upload_id).first()

        if not upload:
            logger.error(f"Upload ID {upload_id} not found")
            return

        if upload.status == STATUS_COMPLETED:
            logger.info(f"Upload {upload_id} already completed")
            return

        upload.status = STATUS_PROCESSING
        db.commit()

        total_records = 0
        processed_records = 0
        batch = []

        with open(file_path, "r", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)

            required_columns = {
                "employee_id",
                "name",
                "email",
                "department",
                "salary",
            }

            if not reader.fieldnames:
                raise ValueError("CSV file is empty.")

            missing = required_columns - set(reader.fieldnames)

            if missing:
                raise ValueError(f"Missing columns: {missing}")

            for row in reader:

                try:
                    employee = Employee(
                        employee_id=row["employee_id"].strip(),
                        name=row["name"].strip(),
                        email=row["email"].strip(),
                        department=row["department"].strip(),
                        salary=float(row["salary"]),
                    )

                    batch.append(employee)
                    total_records += 1

                except Exception as e:
                    logger.warning(f"Skipping row: {row} | Error: {e}")
                    continue

                if len(batch) >= settings.BATCH_SIZE:

                    logger.info(
                        f"Inserting batch of {len(batch)} records..."
                    )

                    db.bulk_save_objects(batch)
                    db.commit()

                    processed_records += len(batch)

                    upload.processed_records = processed_records
                    db.commit()

                    logger.info(
                        f"{processed_records} records inserted."
                    )

                    batch.clear()

            # Insert remaining records
            if batch:

                logger.info(
                    f"Inserting final batch of {len(batch)} records..."
                )

                db.bulk_save_objects(batch)
                db.commit()

                processed_records += len(batch)

                upload.processed_records = processed_records
                db.commit()

        upload.status = STATUS_COMPLETED
        upload.total_records = total_records
        upload.processed_records = processed_records

        db.commit()

        logger.info(
            f"Upload {upload_id} completed successfully."
        )

        if os.path.exists(file_path):
            os.remove(file_path)

    except Exception as e:

        logger.exception(f"Upload {upload_id} failed: {e}")

        db.rollback()

        upload = db.query(Upload).filter(Upload.id == upload_id).first()

        if upload:
            upload.status = STATUS_FAILED
            db.commit()

    finally:
        db.close()