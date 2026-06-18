from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.user import User
from app.models.question import Question, Answer
from app.models.badge import Badge
from app.schemas.question import QuestionCreate, QuestionResponse
from app.schemas.badge import BadgeBase, BadgeResponse
from app.utils.auth import get_current_active_user

router = APIRouter()


async def get_current_admin_user(
    current_user: User = Depends(get_current_active_user)
) -> User:
    """Verify user is an admin"""
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user


@router.post("/questions", response_model=QuestionResponse, status_code=status.HTTP_201_CREATED)
async def create_question(
    question: QuestionCreate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Create a new question (admin only)"""
    # Validate at least one correct answer
    correct_answers = [a for a in question.answers if a.is_correct]
    if len(correct_answers) != 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Question must have exactly one correct answer"
        )
    
    # Create question
    db_question = Question(
        question_text=question.question_text,
        category=question.category,
        difficulty=question.difficulty,
        points=question.points
    )
    db.add(db_question)
    db.flush()
    
    # Create answers
    for answer_data in question.answers:
        db_answer = Answer(
            question_id=db_question.id,
            answer_text=answer_data.answer_text,
            is_correct=answer_data.is_correct,
            explanation=answer_data.explanation
        )
        db.add(db_answer)
    
    db.commit()
    db.refresh(db_question)
    return db_question


@router.get("/questions", response_model=List[QuestionResponse])
async def list_all_questions(
    skip: int = 0,
    limit: int = 100,
    category: str = None,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """List all questions (admin only)"""
    query = db.query(Question)
    
    if category:
        query = query.filter(Question.category == category)
    
    questions = query.offset(skip).limit(limit).all()
    return questions


@router.put("/questions/{question_id}", response_model=QuestionResponse)
async def update_question(
    question_id: int,
    question: QuestionCreate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Update a question (admin only)"""
    db_question = db.query(Question).filter(Question.id == question_id).first()
    
    if not db_question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    # Update question
    db_question.question_text = question.question_text
    db_question.category = question.category
    db_question.difficulty = question.difficulty
    db_question.points = question.points
    
    # Delete old answers
    db.query(Answer).filter(Answer.question_id == question_id).delete()
    
    # Add new answers
    for answer_data in question.answers:
        db_answer = Answer(
            question_id=db_question.id,
            answer_text=answer_data.answer_text,
            is_correct=answer_data.is_correct,
            explanation=answer_data.explanation
        )
        db.add(db_answer)
    
    db.commit()
    db.refresh(db_question)
    return db_question


@router.delete("/questions/{question_id}")
async def delete_question(
    question_id: int,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Delete a question (admin only)"""
    db_question = db.query(Question).filter(Question.id == question_id).first()
    
    if not db_question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    db.delete(db_question)
    db.commit()
    
    return {"message": "Question deleted successfully"}


@router.post("/questions/{question_id}/toggle")
async def toggle_question_active(
    question_id: int,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Toggle question active status (admin only)"""
    db_question = db.query(Question).filter(Question.id == question_id).first()
    
    if not db_question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    db_question.active = not db_question.active
    db.commit()
    
    return {
        "message": f"Question {'activated' if db_question.active else 'deactivated'}",
        "active": db_question.active
    }


@router.post("/badges", response_model=BadgeResponse, status_code=status.HTTP_201_CREATED)
async def create_badge(
    badge: BadgeBase,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Create a new badge (admin only)"""
    db_badge = Badge(**badge.dict())
    db.add(db_badge)
    db.commit()
    db.refresh(db_badge)
    return db_badge


@router.get("/badges", response_model=List[BadgeResponse])
async def list_badges(
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """List all badges (admin only)"""
    badges = db.query(Badge).all()
    return badges


@router.get("/stats/overview")
async def get_platform_stats(
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Get platform statistics (admin only)"""
    from app.models.response import UserResponse
    from sqlalchemy import func
    
    total_users = db.query(func.count(User.id)).scalar()
    total_questions = db.query(func.count(Question.id)).filter(Question.active == True).scalar()
    total_quizzes = db.query(
        func.count(func.distinct(UserResponse.user_id, func.date(UserResponse.answered_at)))
    ).scalar()
    total_responses = db.query(func.count(UserResponse.id)).scalar()
    
    # Average accuracy
    correct_responses = db.query(func.count(UserResponse.id)).filter(
        UserResponse.is_correct == True
    ).scalar()
    avg_accuracy = (correct_responses / total_responses * 100) if total_responses > 0 else 0
    
    # Questions by category
    category_counts = db.query(
        Question.category,
        func.count(Question.id)
    ).filter(Question.active == True).group_by(Question.category).all()
    
    return {
        "total_users": total_users,
        "total_questions": total_questions,
        "total_quizzes_taken": total_quizzes,
        "total_responses": total_responses,
        "average_accuracy": round(avg_accuracy, 2),
        "questions_by_category": {cat: count for cat, count in category_counts}
    }


@router.post("/users/{user_id}/make-admin")
async def make_user_admin(
    user_id: int,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Make a user an admin (admin only)"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user.is_admin = True
    db.commit()
    
    return {"message": f"User {user.name} is now an admin"}

# Made with Bob
