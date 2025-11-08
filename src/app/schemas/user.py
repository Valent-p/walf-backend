from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime, timezone

class UserBase(BaseModel):
    """Base user model with common attributes."""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    fullname: Optional[str] = Field(None, max_length=100)

class UserCreate(UserBase):
    """Model for creating a new user. It requires a password."""
    password: str = Field(..., min_length=8, max_length=16)

class UserUpdate(UserBase):
    """Model for updating an existing user. The password is optional."""
    password: Optional[str] = Field(None, min_length=8, max_length=16)

class UserPublic(UserBase):
    """Model for public data usage, without sensitive info. """
    id: int
    is_active: bool
    created_at: datetime