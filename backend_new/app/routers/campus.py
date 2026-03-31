from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.campus import Campus, CampusCreate
from app.services.campus import get_campuses, get_campus, create_campus
from app.database import SessionLocal
from typing import List

router = APIRouter(prefix="/campuses", tags=["campuses"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[Campus])
def read_campuses(db: Session = Depends(get_db)):
    return get_campuses(db)

@router.get("/{campus_id}", response_model=Campus)
def read_campus(campus_id: int, db: Session = Depends(get_db)):
    db_campus = get_campus(db, campus_id)
    if db_campus is None:
        raise HTTPException(status_code=404, detail="Campus not found")
    return db_campus

@router.post("/", response_model=Campus)
def create_new_campus(campus: CampusCreate, db: Session = Depends(get_db)):
    return create_campus(db, campus)
