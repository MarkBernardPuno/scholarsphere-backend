from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CampusBase(BaseModel):
    name: str
    address: Optional[str] = None
    is_active: Optional[bool] = True

class CampusCreate(CampusBase):
    pass

class Campus(CampusBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
