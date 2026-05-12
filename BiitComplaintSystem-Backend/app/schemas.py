from pydantic import BaseModel
from datetime import date, time, datetime

class LoginRequest(BaseModel):
    login_id: str
    password: str

class LoginResponse(BaseModel):
    role: str
    user_id: str
    full_name: str

class CategoryOut(BaseModel):
    category_id: int
    category_name: str

class SubcategoryOut(BaseModel):
    subcategory_id: int
    subcategory_name: str
    category_id: int

class ComplaintCreate(BaseModel):
    category_id: int
    subcategory_id: int
    location: str
    incident_date: date
    incident_time: time
    description: str
    submitted_by_type: str
    submitted_by_id: str
    submitted_by_name: str

class ComplaintOut(BaseModel):
    complaint_id: int
    category_id: int
    subcategory_id: int
    location: str
    description: str
    effectiveness: str
    status: str
    submitted_dt: datetime

    class Config:
        from_attributes = True
