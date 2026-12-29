from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# Schema for the data required to create a new user
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None

# Schema for the data we return to the frontend (excluding password)
class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: Optional[str] = None
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True