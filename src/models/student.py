from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class StudentProfile(BaseModel):
    student_id: str
    name: str
    topic: str
    skill_level: str  # beginner, intermediate, advanced
    learning_goal: str
    timeline: str  # e.g., "4 weeks", "3 months"
    preferred_learning_style: str  # visual, auditory, kinesthetic, reading
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

class LearningProgress(BaseModel):
    student_id: str
    topic: str
    completion_percentage: float
    scores: list[float]
    weak_topics: list[str]
    time_spent_minutes: int
    last_updated: datetime = datetime.now()

class PracticeQuestion(BaseModel):
    question_id: str
    question_text: str
    question_type: str  # mcq, coding, theory
    difficulty: str  # easy, medium, hard
    options: Optional[list[str]] = None
    correct_answer: str
    explanation: str
    topic: str

class QuizAttempt(BaseModel):
    student_id: str
    question_id: str
    answer: str
    is_correct: bool
    score: float
    timestamp: datetime = datetime.now()
