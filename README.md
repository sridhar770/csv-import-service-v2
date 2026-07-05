# CSV Import Service

A FastAPI project that uploads CSV files asynchronously using Celery and Redis and stores employee data in PostgreSQL.

Final Project Structure

csv-import-service-v2
│
├── app
│   ├── api
│   ├── core
│   ├── db
│   ├── services
│   ├── utils
│   ├── tasks.py
│   ├── schemas.py
│   └── main.py
│
├── uploads
├── logs
├── .env
├── requirements.txt
├── README.md
└── .gitignore

## Features

- Upload CSV
- Background processing using Celery
- Redis message broker
- PostgreSQL database
- Batch inserts
- Upload status tracking
- Employee APIs
- Swagger documentation

## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Celery
- Redis (Memurai)
- Pydantic

## Installation

```bash
git clone <repository>

cd csv-import-service-v2

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

## Configure

Create a `.env`

```env
DATABASE_URL=postgresql+psycopg2://postgres:password@localhost:5432/csv_import

REDIS_URL=redis://localhost:6379/0

UPLOAD_DIR=uploads

BATCH_SIZE=1000
```

## Run Celery

```bash
celery -A app.tasks worker --pool=solo --loglevel=info
```

## Run FastAPI

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

## APIs

POST `/uploads/`

GET `/uploads/`

GET `/uploads/{id}`

GET `/employees/`

GET `/employees/{id}`

## Project Structure

```
app/
api/
core/
db/
services/
utils/
uploads/
logs/
```