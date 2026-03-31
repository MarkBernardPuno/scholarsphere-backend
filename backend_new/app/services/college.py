from sqlalchemy.orm import Session
from app.models.college import College
from app.schemas.college import CollegeCreate

def get_colleges(db: Session):
    return db.query(College).all()

def get_college(db: Session, college_id: int):
    return db.query(College).filter(College.id == college_id).first()

def create_college(db: Session, college: CollegeCreate):
    db_college = College(**college.dict())
    db.add(db_college)
    db.commit()
    db.refresh(db_college)
    return db_college
