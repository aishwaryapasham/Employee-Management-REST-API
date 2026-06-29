from database import get_connection
from models import EmployeeCreate, EmployeeUpdate


def create_employee(emp: EmployeeCreate) -> dict:
    """Insert a new employee into the database."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO employees (name, email, department, position, salary)
        VALUES (?, ?, ?, ?, ?)
    """, (emp.name, emp.email, emp.department, emp.position, emp.salary))

    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return get_employee_by_id(new_id)


def get_all_employees(skip: int = 0, limit: int = 100) -> list[dict]:
    """Retrieve all employees with optional pagination."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees LIMIT ? OFFSET ?", (limit, skip))
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


def get_employee_by_id(employee_id: int) -> dict | None:
    """Retrieve a single employee by their ID."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees WHERE id = ?", (employee_id,))
    row = cursor.fetchone()
    conn.close()

    return dict(row) if row else None


def update_employee(employee_id: int, emp: EmployeeUpdate) -> dict | None:
    """Update only the provided fields for an employee."""
    existing = get_employee_by_id(employee_id)
    if not existing:
        return None

    # Merge: use new value if provided, else keep existing
    updated_data = {
        "name":       emp.name       or existing["name"],
        "email":      emp.email      or existing["email"],
        "department": emp.department or existing["department"],
        "position":   emp.position   or existing["position"],
        "salary":     emp.salary     if emp.salary is not None else existing["salary"],
    }

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE employees
        SET name = ?, email = ?, department = ?, position = ?, salary = ?
        WHERE id = ?
    """, (
        updated_data["name"],
        updated_data["email"],
        updated_data["department"],
        updated_data["position"],
        updated_data["salary"],
        employee_id
    ))

    conn.commit()
    conn.close()

    return get_employee_by_id(employee_id)


def delete_employee(employee_id: int) -> bool:
    """Delete an employee. Returns True if deleted, False if not found."""
    existing = get_employee_by_id(employee_id)
    if not existing:
        return False

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM employees WHERE id = ?", (employee_id,))
    conn.commit()
    conn.close()

    return True


def search_employees_by_department(department: str) -> list[dict]:
    """Search employees by department name (case-insensitive)."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM employees WHERE LOWER(department) = LOWER(?)",
        (department,)
    )
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]