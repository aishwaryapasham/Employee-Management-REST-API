# Employee Management REST API

A simple FastAPI project for managing employees using SQLite.

## Features

- FastAPI-based REST API
- SQLAlchemy ORM layer
- SQLite database storage
- Employee CRUD endpoints

## Project Structure

- `main.py` - FastAPI application entrypoint
- `database.py` - SQLite connection setup
- `models.py` - SQLAlchemy models
- `crud.py` - data access functions
- `routes/employees.py` - employee endpoints
- `requirements.txt` - required Python packages

## Setup

```powershell
cd c:\Users\Aishwarya\OneDrive\Desktop\employee_api
python -m venv venv
. .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
uvicorn main:app --reload
```

Open the docs at:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

## API Endpoints

- `GET /employees/` - list employees
- `POST /employees/` - create employee
- `GET /employees/{employee_id}` - retrieve employee

## Notes

- Database file created automatically as `employees.db`
- Add `employees.db` to `.gitignore` if you don't want the database file in source control
