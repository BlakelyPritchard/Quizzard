from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class BadgeBase(BaseModel):
    name: str
    description: Optional[str] = None
    icon_emoji: Optional[str] = None
    requirement_type: str
    requirement_value: Optional[int] = None


class BadgeResponse(BadgeBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class UserBadgeResponse(BaseModel):
    id: int
    user_id: int
    badge: BadgeResponse
    earned_at: datetime
    
    class Config:
        from_attributes = True
