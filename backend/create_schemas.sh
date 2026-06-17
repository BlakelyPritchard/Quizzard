#!/bin/bash

# Create user schemas
cat > app/schemas/user.py << 'PYEOF'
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
PYEOF

# Create question schemas
cat > app/schemas/question.py << 'PYEOF'
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class AnswerBase(BaseModel):
    answer_text: str
    is_correct: bool
    explanation: Optional[str] = None


class AnswerCreate(AnswerBase):
    pass


class AnswerResponse(AnswerBase):
    id: int
    question_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class QuestionBase(BaseModel):
    question_text: str
    category: str
    difficulty: str
    points: int = 10


class QuestionCreate(QuestionBase):
    answers: List[AnswerCreate]


class QuestionResponse(QuestionBase):
    id: int
    active: bool
    created_at: datetime
    answers: List[AnswerResponse]
    
    class Config:
        from_attributes = True
PYEOF

# Create quiz schemas
cat > app/schemas/quiz.py << 'PYEOF'
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class QuizRequest(BaseModel):
    category: Optional[str] = None
    difficulty: Optional[str] = None
    num_questions: int = 5


class QuizQuestionResponse(BaseModel):
    id: int
    question_text: str
    category: str
    difficulty: str
    points: int
    answers: List[dict]  # Without is_correct field


class QuizResponse(BaseModel):
    quiz_id: str
    questions: List[QuizQuestionResponse]
    total_points: int


class AnswerSubmission(BaseModel):
    question_id: int
    answer_id: int
    time_taken_seconds: Optional[int] = None


class QuizSubmission(BaseModel):
    quiz_id: str
    answers: List[AnswerSubmission]


class QuestionResult(BaseModel):
    question_id: int
    is_correct: bool
    correct_answer_id: int
    explanation: str
    points_earned: int


class QuizResult(BaseModel):
    total_questions: int
    correct_answers: int
    total_points_earned: int
    percentage: float
    results: List[QuestionResult]
    streak_updated: bool
    new_streak: int
    badges_earned: List[str]
PYEOF

# Create badge schemas
cat > app/schemas/badge.py << 'PYEOF'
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
PYEOF

echo "All schema files created successfully!"
