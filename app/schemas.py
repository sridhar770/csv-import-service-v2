from datetime import datetime
from decimal import Decimal


from pydantic import BaseModel, ConfigDict


class UploadBase(BaseModel):
    file_name: str
    status: str


class UploadCreateResponse(UploadBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True
    )


class UploadStatusResponse(UploadBase):
    id: int
    total_records: int
    processed_records: int
    uploaded_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


class UploadListResponse(BaseModel):
    uploads: list[UploadStatusResponse]


class EmployeeResponse(BaseModel):
    id: int
    employee_id: str
    name: str
    email: str
    department: str | None = None
    salary: Decimal | None = None

    class Config:
        from_attributes = True