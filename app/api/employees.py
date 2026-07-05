from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import Employee

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.get("/")
def get_all_employees(
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(100, ge=1, le=1000, description="Records per page"),
    db: Session = Depends(get_db),
):
    skip = (page - 1) * limit

    total_records = db.query(Employee).count()

    employees = (
        db.query(Employee)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return {
        "page": page,
        "limit": limit,
        "total_records": total_records,
        "total_pages": (total_records + limit - 1) // limit,
        "data": employees,
    }


@router.get("/{employee_id}")
def get_employee(
    employee_id: str,
    db: Session = Depends(get_db),
):
    employee = (
        db.query(Employee)
        .filter(Employee.employee_id == employee_id)
        .first()
    )

    if employee is None:
        return {
            "message": "Employee not found"
        }

    return employee