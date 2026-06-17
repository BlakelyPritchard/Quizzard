from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import List, Optional
from app.core.database import get_db
from app.models.user import User
from app.models.response import UserResponse
from pydantic import BaseModel

router = APIRouter()


class LeaderboardEntry(BaseModel):
    rank: int
    user_id: int
    name: str
    team: Optional[str]
    total_points: int
    current_streak: int
    quizzes_completed: int
    
    class Config:
        from_attributes = True


@router.get("/global", response_model=List[LeaderboardEntry])
async def get_global_leaderboard(
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get global leaderboard (all time)"""
    users = db.query(User).order_by(desc(User.total_points)).limit(limit).all()
    
    leaderboard = []
    for rank, user in enumerate(users, start=1):
        # Count quizzes
        quizzes_completed = db.query(
            func.count(func.distinct(func.date(UserResponse.answered_at)))
        ).filter(UserResponse.user_id == user.id).scalar() or 0
        
        leaderboard.append(LeaderboardEntry(
            rank=rank,
            user_id=user.id,
            name=user.name,
            team=user.team,
            total_points=user.total_points,
            current_streak=user.current_streak,
            quizzes_completed=quizzes_completed
        ))
    
    return leaderboard


@router.get("/weekly", response_model=List[LeaderboardEntry])
async def get_weekly_leaderboard(
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get this week's leaderboard"""
    from datetime import datetime, timedelta
    
    week_ago = datetime.utcnow() - timedelta(days=7)
    
    # Get points earned this week
    weekly_points = db.query(
        UserResponse.user_id,
        func.sum(func.case(
            (UserResponse.is_correct == True, 10),
            else_=0
        )).label('weekly_points')
    ).filter(
        UserResponse.answered_at >= week_ago
    ).group_by(UserResponse.user_id).subquery()
    
    users = db.query(
        User,
        func.coalesce(weekly_points.c.weekly_points, 0).label('points')
    ).outerjoin(
        weekly_points, User.id == weekly_points.c.user_id
    ).order_by(desc('points')).limit(limit).all()
    
    leaderboard = []
    for rank, (user, points) in enumerate(users, start=1):
        quizzes_completed = db.query(
            func.count(func.distinct(func.date(UserResponse.answered_at)))
        ).filter(
            UserResponse.user_id == user.id,
            UserResponse.answered_at >= week_ago
        ).scalar() or 0
        
        leaderboard.append(LeaderboardEntry(
            rank=rank,
            user_id=user.id,
            name=user.name,
            team=user.team,
            total_points=int(points),
            current_streak=user.current_streak,
            quizzes_completed=quizzes_completed
        ))
    
    return leaderboard


@router.get("/team/{team_name}", response_model=List[LeaderboardEntry])
async def get_team_leaderboard(
    team_name: str,
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get leaderboard for a specific team"""
    users = db.query(User).filter(
        User.team == team_name
    ).order_by(desc(User.total_points)).limit(limit).all()
    
    leaderboard = []
    for rank, user in enumerate(users, start=1):
        quizzes_completed = db.query(
            func.count(func.distinct(func.date(UserResponse.answered_at)))
        ).filter(UserResponse.user_id == user.id).scalar() or 0
        
        leaderboard.append(LeaderboardEntry(
            rank=rank,
            user_id=user.id,
            name=user.name,
            team=user.team,
            total_points=user.total_points,
            current_streak=user.current_streak,
            quizzes_completed=quizzes_completed
        ))
    
    return leaderboard


@router.get("/streaks", response_model=List[LeaderboardEntry])
async def get_streak_leaderboard(
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get leaderboard by current streak"""
    users = db.query(User).order_by(desc(User.current_streak)).limit(limit).all()
    
    leaderboard = []
    for rank, user in enumerate(users, start=1):
        quizzes_completed = db.query(
            func.count(func.distinct(func.date(UserResponse.answered_at)))
        ).filter(UserResponse.user_id == user.id).scalar() or 0
        
        leaderboard.append(LeaderboardEntry(
            rank=rank,
            user_id=user.id,
            name=user.name,
            team=user.team,
            total_points=user.total_points,
            current_streak=user.current_streak,
            quizzes_completed=quizzes_completed
        ))
    
    return leaderboard

# Made with Bob
