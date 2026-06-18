from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
import uuid
from datetime import datetime, date
from app.core.database import get_db
from app.models.user import User
from app.models.question import Question, Answer
from app.models.response import UserResponse
from app.models.badge import Badge, UserBadge
from app.schemas.quiz import (
    QuizRequest,
    QuizResponse,
    QuizQuestionResponse,
    QuizSubmission,
    QuizResult,
    QuestionResult
)
from app.utils.auth import get_current_active_user

router = APIRouter()

# In-memory storage for active quizzes (in production, use Redis)
active_quizzes = {}


@router.post("/daily", response_model=QuizResponse)
async def get_daily_quiz(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get today's daily quiz (5 questions)"""
    # Get 5 random questions
    questions = db.query(Question).filter(
        Question.active == True
    ).order_by(func.random()).limit(5).all()
    
    if len(questions) < 5:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Not enough questions available"
        )
    
    # Generate quiz ID
    quiz_id = str(uuid.uuid4())
    
    # Store quiz info
    active_quizzes[quiz_id] = {
        "user_id": current_user.id,
        "question_ids": [q.id for q in questions],
        "created_at": datetime.utcnow()
    }
    
    # Format response (hide correct answers)
    quiz_questions = []
    total_points = 0
    
    for question in questions:
        answers = [
            {
                "id": answer.id,
                "answer_text": answer.answer_text,
                "is_correct": answer.is_correct,
                "explanation": answer.explanation
            }
            for answer in question.answers
        ]
        
        quiz_questions.append(QuizQuestionResponse(
            id=question.id,
            question_text=question.question_text,
            category=question.category,
            difficulty=question.difficulty,
            points=question.points,
            answers=answers
        ))
        total_points += question.points
    
    return QuizResponse(
        quiz_id=quiz_id,
        questions=quiz_questions,
        total_points=total_points
    )


@router.post("/random", response_model=QuizResponse)
async def get_random_quiz(
    request: QuizRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get a random quiz with optional filters"""
    query = db.query(Question).filter(Question.active == True)
    
    # Apply filters
    if request.category:
        query = query.filter(Question.category == request.category)
    if request.difficulty:
        query = query.filter(Question.difficulty == request.difficulty)
    
    # Get random questions
    questions = query.order_by(func.random()).limit(request.num_questions).all()
    
    if len(questions) < request.num_questions:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Not enough questions available (found {len(questions)}, requested {request.num_questions})"
        )
    
    # Generate quiz ID
    quiz_id = str(uuid.uuid4())
    
    # Store quiz info
    active_quizzes[quiz_id] = {
        "user_id": current_user.id,
        "question_ids": [q.id for q in questions],
        "created_at": datetime.utcnow()
    }
    
    # Format response
    quiz_questions = []
    total_points = 0
    
    for question in questions:
        answers = [
            {
                "id": answer.id,
                "answer_text": answer.answer_text,
                "is_correct": answer.is_correct,
                "explanation": answer.explanation
            }
            for answer in question.answers
        ]
        
        quiz_questions.append(QuizQuestionResponse(
            id=question.id,
            question_text=question.question_text,
            category=question.category,
            difficulty=question.difficulty,
            points=question.points,
            answers=answers
        ))
        total_points += question.points
    
    return QuizResponse(
        quiz_id=quiz_id,
        questions=quiz_questions,
        total_points=total_points
    )


@router.post("/submit", response_model=QuizResult)
async def submit_quiz(
    submission: QuizSubmission,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Submit quiz answers and get results"""
    # Verify quiz exists
    if submission.quiz_id not in active_quizzes:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found or expired"
        )
    
    quiz_info = active_quizzes[submission.quiz_id]
    
    # Verify user owns this quiz
    if quiz_info["user_id"] != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to submit this quiz"
        )
    
    # Process answers
    results = []
    correct_count = 0
    total_points_earned = 0
    total_questions = len(submission.answers)
    points_per_question = 100 // total_questions if total_questions > 0 else 20  # 20 points for 5 questions
    
    for answer_submission in submission.answers:
        # Get question and correct answer
        question = db.query(Question).filter(
            Question.id == answer_submission.question_id
        ).first()
        
        if not question:
            continue
        
        correct_answer = db.query(Answer).filter(
            Answer.question_id == question.id,
            Answer.is_correct == True
        ).first()
        
        submitted_answer = db.query(Answer).filter(
            Answer.id == answer_submission.answer_id
        ).first()
        
        is_correct = submitted_answer and submitted_answer.is_correct
        points_earned = points_per_question if is_correct else 0
        
        if is_correct:
            correct_count += 1
            total_points_earned += points_earned
        
        # Save user response
        user_response = UserResponse(
            user_id=current_user.id,
            question_id=question.id,
            answer_id=answer_submission.answer_id,
            is_correct=is_correct,
            time_taken_seconds=answer_submission.time_taken_seconds
        )
        db.add(user_response)
        
        # Add to results
        results.append(QuestionResult(
            question_id=question.id,
            is_correct=is_correct,
            correct_answer_id=correct_answer.id,
            explanation=correct_answer.explanation or "No explanation available",
            points_earned=points_earned
        ))
    
    # Update user points
    current_user.total_points += total_points_earned
    
    # Update streak
    today = date.today()
    streak_updated = False
    
    if current_user.last_quiz_date:
        last_quiz = current_user.last_quiz_date.date()
        days_diff = (today - last_quiz).days
        
        if days_diff == 1:
            # Consecutive day - increment streak
            current_user.current_streak += 1
            streak_updated = True
        elif days_diff > 1:
            # Streak broken - reset
            current_user.current_streak = 1
            streak_updated = True
    else:
        # First quiz
        current_user.current_streak = 1
        streak_updated = True
    
    # Update longest streak
    if current_user.current_streak > current_user.longest_streak:
        current_user.longest_streak = current_user.current_streak
    
    current_user.last_quiz_date = datetime.utcnow()
    
    # Check for new badges
    badges_earned = []
    badges_earned.extend(check_and_award_badges(current_user, db))
    
    db.commit()
    
    # Clean up quiz
    del active_quizzes[submission.quiz_id]
    
    # Calculate percentage
    total_questions = len(submission.answers)
    percentage = (correct_count / total_questions * 100) if total_questions > 0 else 0
    
    return QuizResult(
        total_questions=total_questions,
        correct_answers=correct_count,
        total_points_earned=total_points_earned,
        percentage=round(percentage, 2),
        results=results,
        streak_updated=streak_updated,
        new_streak=current_user.current_streak,
        badges_earned=badges_earned
    )


def check_and_award_badges(user: User, db: Session) -> List[str]:
    """Check if user earned any new badges"""
    badges_earned = []
    
    # Get all badges
    all_badges = db.query(Badge).all()
    
    # Get user's existing badges
    existing_badge_ids = [ub.badge_id for ub in user.badges]
    
    for badge in all_badges:
        if badge.id in existing_badge_ids:
            continue
        
        # Check if user meets requirements
        earned = False
        
        if badge.requirement_type == "streak":
            earned = user.current_streak >= badge.requirement_value
        elif badge.requirement_type == "points":
            earned = user.total_points >= badge.requirement_value
        elif badge.requirement_type == "longest_streak":
            earned = user.longest_streak >= badge.requirement_value
        
        if earned:
            # Award badge
            user_badge = UserBadge(
                user_id=user.id,
                badge_id=badge.id
            )
            db.add(user_badge)
            badges_earned.append(f"{badge.icon_emoji} {badge.name}")
    
    return badges_earned


@router.get("/categories")
async def get_categories(db: Session = Depends(get_db)):
    """Get all available question categories"""
    categories = db.query(Question.category).distinct().all()
    return {"categories": [cat[0] for cat in categories]}


@router.get("/stats")
async def get_quiz_stats(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get user's quiz statistics"""
    total_responses = db.query(func.count(UserResponse.id)).filter(
        UserResponse.user_id == current_user.id
    ).scalar() or 0
    
    correct_responses = db.query(func.count(UserResponse.id)).filter(
        UserResponse.user_id == current_user.id,
        UserResponse.is_correct == True
    ).scalar() or 0
    
    # Get stats by category
    category_stats = db.query(
        Question.category,
        func.count(UserResponse.id).label('total'),
        func.sum(func.cast(UserResponse.is_correct, db.Integer)).label('correct')
    ).join(
        UserResponse, Question.id == UserResponse.question_id
    ).filter(
        UserResponse.user_id == current_user.id
    ).group_by(Question.category).all()
    
    return {
        "total_questions_answered": total_responses,
        "correct_answers": correct_responses,
        "accuracy": round((correct_responses / total_responses * 100), 2) if total_responses > 0 else 0,
        "by_category": [
            {
                "category": cat,
                "total": total,
                "correct": correct or 0,
                "accuracy": round((correct or 0) / total * 100, 2) if total > 0 else 0
            }
            for cat, total, correct in category_stats
        ]
    }

@router.post("/by-category", response_model=QuizResponse)
async def get_quiz_by_category(
    request: QuizRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get a quiz filtered by category
    
    Example categories:
    - Watson AI
    - Cloud & Infrastructure
    - Security
    - Data & Analytics
    - Industry Solutions
    - Sales Skills
    - Automation & AIOps
    """
    # Validate category exists
    category_exists = db.query(Question).filter(
        Question.category == request.category,
        Question.active == True
    ).first()
    
    if not category_exists:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category '{request.category}' not found or has no active questions"
        )
    
    # Get questions from specified category
    query = db.query(Question).filter(
        Question.category == request.category,
        Question.active == True
    )
    
    # Apply difficulty filter if specified
    if request.difficulty:
        query = query.filter(Question.difficulty == request.difficulty)
    
    # Get random questions
    questions = query.order_by(func.random()).limit(request.num_questions).all()
    
    if len(questions) < request.num_questions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Not enough questions available in category '{request.category}'. Available: {len(questions)}, Requested: {request.num_questions}"
        )
    
    # Generate quiz ID
    quiz_id = str(uuid.uuid4())
    
    # Store quiz info
    active_quizzes[quiz_id] = {
        "user_id": current_user.id,
        "question_ids": [q.id for q in questions],
        "created_at": datetime.utcnow()
    }
    
    # Format response
    quiz_questions = []
    for question in questions:
        answers = [
            {
                "id": answer.id,
                "answer_text": answer.answer_text,
                "is_correct": answer.is_correct,
                "explanation": answer.explanation
            }
            for answer in question.answers
        ]
        
        quiz_questions.append(QuizQuestionResponse(
            id=question.id,
            question_text=question.question_text,
            category=question.category,
            difficulty=question.difficulty,
            points=question.points,
            answers=answers
        ))
    
    total_points = sum(q.points for q in questions)
    
    return QuizResponse(
        quiz_id=quiz_id,
        questions=quiz_questions,
        total_points=total_points
    )


# Made with Bob
