from pydantic import BaseModel, Field
from typing import Optional


# ──────────────────────────────────────────
# Request Models (used for input validation)
# ──────────────────────────────────────────

class EmployeeCreate(BaseModel):
    """Schema for creating a new employee."""
    name:       str   = Field(..., min_length=2, max_length=100, example="Alice Johnson")
    email:      str   = Field(..., example="alice@company.com")
    department: str   = Field(..., min_length=2, max_length=50,  example="Engineering")
    position:   str   = Field(..., min_length=2, max_length=50,  example="Backend Developer")
    salary:     float = Field(..., gt=0, example=75000.00)


class EmployeeUpdate(BaseModel):
    """Schema for partially updating an employee (all fields optional)."""
    name:       Optional[str]   = Field(None, min_length=2, max_length=100)
    email:      Optional[str]   = None
    department: Optional[str]   = Field(None, min_length=2, max_length=50)
    position:   Optional[str]   = Field(None, min_length=2, max_length=50)
    salary:     Optional[float] = Field(None, gt=0)


# ──────────────────────────────────────────
# Response Models (used for output shaping)
# ──────────────────────────────────────────

class EmployeeResponse(BaseModel):
    """Schema for returning employee data in API responses."""
    id:         int
    name:       str
    email:      str
    department: str
    position:   str
    salary:     float
    created_at: str

    class Config:
        from_attributes = True  # Allows dict-like objects to be serialized