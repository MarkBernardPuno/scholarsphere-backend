from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DepartmentBase(BaseModel):
    campus_id: int
    college_id: int
    name: str
    is_active: Optional[bool] = True

class DepartmentCreate(DepartmentBase):
    pass

class Department(DepartmentBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
