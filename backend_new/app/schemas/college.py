from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CollegeBase(BaseModel):
    campus_id: int
    name: str
    is_active: Optional[bool] = True

class CollegeCreate(CollegeBase):
    pass

class College(CollegeBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
