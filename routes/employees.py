from fastapi import APIRouter, HTTPException, status, Query
from models import EmployeeCreate, EmployeeUpdate, EmployeeResponse
import crud

# Create a router — all routes here will be prefixed with /employees
router = APIRouter(
    prefix="/employees",
    tags=["Employees"]  # Groups routes in Swagger UI
)


# ─────────────────────────────────────────────────────────────
# POST /employees  →  Create a new employee
# ─────────────────────────────────────────────────────────────
@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new employee"
)
def create_employee(employee: EmployeeCreate):
    try:
        return crud.create_employee(employee)
    except Exception as e:
        if "UNIQUE constraint failed" in str(e):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"An employee with email '{employee.email}' already exists."
            )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred."
        )


# ─────────────────────────────────────────────────────────────
# GET /employees  →  List all employees (with pagination)
# ─────────────────────────────────────────────────────────────
@router.get(
    "/",
    response_model=list[EmployeeResponse],
    status_code=status.HTTP_200_OK,
    summary="Get all employees"
)
def get_all_employees(
    skip:  int = Query(default=0,   ge=0,  description="Records to skip"),
    limit: int = Query(default=100, ge=1, le=500, description="Max records to return")
):
    return crud.get_all_employees(skip=skip, limit=limit)


# ─────────────────────────────────────────────────────────────
# GET /employees/search  →  Search by department
# ─────────────────────────────────────────────────────────────
@router.get(
    "/search",
    response_model=list[EmployeeResponse],
    status_code=status.HTTP_200_OK,
    summary="Search employees by department"
)
def search_by_department(
    department: str = Query(..., description="Department name to filter by")
):
    results = crud.search_employees_by_department(department)
    if not results:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No employees found in department: '{department}'"
        )
    return results


# ─────────────────────────────────────────────────────────────
# GET /employees/{id}  →  Get one employee by ID
# ─────────────────────────────────────────────────────────────
@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse,
    status_code=status.HTTP_200_OK,
    summary="Get employee by ID"
)
def get_employee(employee_id: int):
    employee = crud.get_employee_by_id(employee_id)
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with ID {employee_id} not found."
        )
    return employee


# ─────────────────────────────────────────────────────────────
# PUT /employees/{id}  →  Update an employee
# ─────────────────────────────────────────────────────────────
@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse,
    status_code=status.HTTP_200_OK,
    summary="Update an employee"
)
def update_employee(employee_id: int, employee: EmployeeUpdate):
    try:
        updated = crud.update_employee(employee_id, employee)
        if not updated:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Employee with ID {employee_id} not found."
            )
        return updated
    except HTTPException:
        raise
    except Exception as e:
        if "UNIQUE constraint failed" in str(e):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Email '{employee.email}' is already in use."
            )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred."
        )


# ─────────────────────────────────────────────────────────────
# DELETE /employees/{id}  →  Delete an employee
# ─────────────────────────────────────────────────────────────
@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete an employee"
)
def delete_employee(employee_id: int):
    deleted = crud.delete_employee(employee_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with ID {employee_id} not found."
        )
    return {
        "message": f"Employee with ID {employee_id} has been successfully deleted.",
        "id": employee_id
    }