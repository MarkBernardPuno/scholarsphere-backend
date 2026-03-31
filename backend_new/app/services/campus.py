from sqlalchemy.orm import Session
from app.models.campus import Campus
from app.schemas.campus import CampusCreate

def get_campuses(db: Session):
    return db.query(Campus).all()

def get_campus(db: Session, campus_id: int):
    return db.query(Campus).filter(Campus.id == campus_id).first()

def create_campus(db: Session, campus: CampusCreate):
    db_campus = Campus(**campus.dict())
    db.add(db_campus)
    db.commit()
    db.refresh(db_campus)
    return db_campus
