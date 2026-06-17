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
