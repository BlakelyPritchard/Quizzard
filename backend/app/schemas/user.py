from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr
    name: str
    team: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(UserBase):
    id: int
    total_points: int
    current_streak: int
    longest_streak: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class UserStats(BaseModel):
    user_id: int
    total_points: int
    current_streak: int
    longest_streak: int
    quizzes_completed: int
    average_score: float
    badges_earned: int
    rank: Optional[int] = None
