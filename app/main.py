from fastapi import FastAPI

from app.db.database import engine, Base
from app.api.uploads import router as upload_router
from app.api.employees import router as employee_router

# Import models so SQLAlchemy registers all tables
from app.db import models

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CSV Import Service",
    description="Asynchronous CSV Import Service using FastAPI, Celery, Redis and SQLite",
    version="2.0.0"
)

# Register API routes
app.include_router(upload_router)
app.include_router(employee_router)


@app.get("/")
def home():
    return {
        "message": "CSV Import Service is Running Successfully"
    }