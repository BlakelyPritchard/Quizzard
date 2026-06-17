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
