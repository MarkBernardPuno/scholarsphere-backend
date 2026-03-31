from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.college import College, CollegeCreate
from app.services.college import get_colleges, get_college, create_college
from app.database import SessionLocal
from typing import List

router = APIRouter(prefix="/colleges", tags=["colleges"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[College])
def read_colleges(db: Session = Depends(get_db)):
    return get_colleges(db)

@router.get("/{college_id}", response_model=College)
def read_college(college_id: int, db: Session = Depends(get_db)):
    db_college = get_college(db, college_id)
    if db_college is None:
        raise HTTPException(status_code=404, detail="College not found")
    return db_college

@router.post("/", response_model=College)
def create_new_college(college: CollegeCreate, db: Session = Depends(get_db)):
    return create_college(db, college)
