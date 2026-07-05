from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Numeric,
)

from app.db.database import Base
from app.utils.constants import STATUS_PENDING


class Upload(Base):
    __tablename__ = "uploads"

    id = Column(Integer, primary_key=True, index=True)

    file_name = Column(String(255), nullable=False)

    status = Column(
        String(20),
        default=STATUS_PENDING,
        nullable=False
    )

    total_records = Column(Integer, default=0)

    processed_records = Column(Integer, default=0)

    uploaded_at = Column(
        DateTime,
        default=datetime.utcnow
    )


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        String(50),
        nullable=False,
        index=True
    )

    name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        nullable=False,
        index=True
    )

    department = Column(String(100))

    salary = Column(Numeric(10, 2))