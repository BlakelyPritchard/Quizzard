from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from app.core.database import get_db
from app.core.config import settings
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin, UserResponse, UserStats
from app.utils.auth import (
    get_password_hash,
    verify_password,
    create_access_token,
    get_current_active_user
)

router = APIRouter()


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(user: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    db_user = User(
        email=user.email,
        name=user.name,
        team=user.team,
        hashed_password=get_password_hash(user.password)
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": db_user.email},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse.from_orm(db_user)
    }


@router.post("/login")
async def login(
    user_login: UserLogin,
    db: Session = Depends(get_db)
):
    """Login and get access token"""
    # Find user
    user = db.query(User).filter(User.email == user_login.email).first()
    
    if not user or not verify_password(user_login.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse.from_orm(user)
    }


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: User = Depends(get_current_active_user)
):
    """Get current user information"""
    return current_user


@router.get("/stats", response_model=UserStats)
@router.get("/me/stats", response_model=UserStats)
async def get_user_stats(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get current user statistics"""
    from app.models.response import UserResponse as UserResponseModel
    from app.models.badge import UserBadge
    from sqlalchemy import func
    
    # Count quizzes completed (distinct dates)
    quizzes_completed = db.query(
        func.count(func.distinct(func.date(UserResponseModel.answered_at)))
    ).filter(UserResponseModel.user_id == current_user.id).scalar() or 0
    
    # Calculate average score
    total_responses = db.query(func.count(UserResponseModel.id)).filter(
        UserResponseModel.user_id == current_user.id
    ).scalar() or 0
    
    correct_responses = db.query(func.count(UserResponseModel.id)).filter(
        UserResponseModel.user_id == current_user.id,
        UserResponseModel.is_correct == True
    ).scalar() or 0
    
    average_score = (correct_responses / total_responses * 100) if total_responses > 0 else 0.0
    
    # Count badges
    badges_earned = db.query(func.count(UserBadge.id)).filter(
        UserBadge.user_id == current_user.id
    ).scalar() or 0
    
    # Calculate rank (users with more points)
    rank = db.query(func.count(User.id)).filter(
        User.total_points > current_user.total_points
    ).scalar() + 1
    
    return UserStats(
        user_id=current_user.id,
        total_points=current_user.total_points,
        current_streak=current_user.current_streak,
        longest_streak=current_user.longest_streak,
        quizzes_completed=quizzes_completed,
        average_score=round(average_score, 2),
        badges_earned=badges_earned,
        rank=rank
    )

@router.get("/badges")
@router.get("/me/badges")
async def get_user_badges(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get current user's badges"""
    from app.models.badge import UserBadge, Badge
    
    user_badges = db.query(UserBadge).filter(
        UserBadge.user_id == current_user.id
    ).all()
    
    badges = []
    for ub in user_badges:
        badge = db.query(Badge).filter(Badge.id == ub.badge_id).first()
        if badge:
            badges.append({
                "id": badge.id,
                "name": badge.name,
                "description": badge.description,
                "icon_emoji": badge.icon_emoji,
                "earned_at": ub.earned_at
            })
    
    return badges

# Made with Bob
