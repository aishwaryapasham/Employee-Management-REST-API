from fastapi import FastAPI
from database import init_db
from routes.employees import router as employee_router

# ─────────────────────────────────────────────────────────────
# App metadata — shows up in Swagger UI (/docs)
# ─────────────────────────────────────────────────────────────
app = FastAPI(
    title="Employee Management REST API",
    description="""
## 👥 Employee Management System

A production-ready REST API built with **FastAPI** and **SQLite** to manage employee records.

### Features
- ✅ Full **CRUD** operations (Create, Read, Update, Delete)
- ✅ **Pydantic** input validation with descriptive error messages
- ✅ Proper **HTTP status codes** (200, 201, 404, 409, 422, 500)
- ✅ **Pagination** support via skip/limit query params
- ✅ **Department search** endpoint
- ✅ Auto-generated **Swagger UI** documentation
    """,
    version="1.0.0"
)


# ─────────────────────────────────────────────────────────────
# Startup event — runs once when server starts
# ─────────────────────────────────────────────────────────────
@app.on_event("startup")
def on_startup():
    """Initialize the database on server startup."""
    init_db()


# ─────────────────────────────────────────────────────────────
# Register routers
# ─────────────────────────────────────────────────────────────
app.include_router(employee_router)


# ─────────────────────────────────────────────────────────────
# Root health check
# ─────────────────────────────────────────────────────────────
@app.get("/", tags=["Health"])
def root():
    """Health check — confirms the API is running."""
    return {
        "status": "✅ API is running",
        "docs":   "Visit /docs for Swagger UI",
        "redoc":  "Visit /redoc for ReDoc UI"
    }