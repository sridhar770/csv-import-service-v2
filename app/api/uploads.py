import os
import shutil

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.logger import logger
from app.db.database import get_db
from app.db.models import Upload
from app.schemas import (
    UploadCreateResponse,
    UploadStatusResponse,
    UploadListResponse,
)
from app.tasks import process_csv
from app.utils.constants import (
    STATUS_PENDING,
    ALLOWED_EXTENSIONS,
)

router = APIRouter(
    prefix="/uploads",
    tags=["Uploads"],
)


@router.post(
    "/",
    response_model=UploadCreateResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    try:
        if not file.filename:
            raise HTTPException(
                status_code=400,
                detail="Filename is missing",
            )

        extension = os.path.splitext(file.filename)[1].lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail="Only CSV files are allowed",
            )

        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

        safe_name = os.path.basename(file.filename)

        file_path = os.path.join(
            settings.UPLOAD_DIR,
            safe_name,
        )

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        upload = Upload(
            file_name=safe_name,
            status=STATUS_PENDING,
            total_records=0,
            processed_records=0,
        )

        db.add(upload)
        db.commit()
        db.refresh(upload)

        process_csv.delay(upload.id, file_path)

        return UploadCreateResponse.model_validate(upload)

    except HTTPException:
        raise

    except Exception as e:
        db.rollback()
        logger.exception("Upload failed")
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )


@router.get(
    "/",
    response_model=UploadListResponse,
)
def get_all_uploads(
    db: Session = Depends(get_db),
):
    uploads = (
        db.query(Upload)
        .order_by(Upload.uploaded_at.desc())
        .all()
    )

    return UploadListResponse(
        uploads=uploads,
    )


@router.get(
    "/{upload_id}",
    response_model=UploadStatusResponse,
)
def get_upload_status(
    upload_id: int,
    db: Session = Depends(get_db),
):
    upload = (
        db.query(Upload)
        .filter(Upload.id == upload_id)
        .first()
    )

    if upload is None:
        raise HTTPException(
            status_code=404,
            detail="Upload not found",
        )

    return UploadStatusResponse.model_validate(upload)

@router.get(
    "/{upload_id}",
    response_model=UploadStatusResponse,
)
def get_upload_by_id(
    upload_id: int,
    db: Session = Depends(get_db),
):
    upload = (
        db.query(Upload)
        .filter(Upload.id == upload_id)
        .first()
    )

    if upload is None:
        raise HTTPException(
            status_code=404,
            detail="Upload not found",
        )

    return upload