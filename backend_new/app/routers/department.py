from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.department import Department, DepartmentCreate
from app.services.department import get_departments, get_department, create_department
from app.database import SessionLocal
from typing import List

router = APIRouter(prefix="/departments", tags=["departments"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[Department])
def read_departments(db: Session = Depends(get_db)):
    return get_departments(db)

@router.get("/{department_id}", response_model=Department)
def read_department(department_id: int, db: Session = Depends(get_db)):
    db_department = get_department(db, department_id)
    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return db_department

@router.post("/", response_model=Department)
def create_new_department(department: DepartmentCreate, db: Session = Depends(get_db)):
    return create_department(db, department)
