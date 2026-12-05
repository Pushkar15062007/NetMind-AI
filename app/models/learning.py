from datetime import datetime
from app.extensions import db

class Lesson(db.Model):
    __tablename__ = "lessons"

    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(64), nullable=False)  # Networking, Cybersecurity
    title = db.Column(db.String(256), nullable=False)
    summary = db.Column(db.Text, nullable=True)
    content = db.Column(db.Text, nullable=False)
    practice_prompt = db.Column(db.Text, nullable=True)

    quizzes = db.relationship("Quiz", backref="lesson", cascade="all, delete-orphan", lazy=True)

class Quiz(db.Model):
    __tablename__ = "quizzes"

    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey("lessons.id"), nullable=False)
    question = db.Column(db.Text, nullable=False)
    options_json = db.Column(db.Text, nullable=False)
    correct_option = db.Column(db.Integer, nullable=False)
    explanation = db.Column(db.Text, nullable=True)

class LessonProgress(db.Model):
    __tablename__ = "lesson_progress"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    lesson_id = db.Column(db.Integer, db.ForeignKey("lessons.id"), nullable=False)
    status = db.Column(db.String(32), default="Completed")
    score = db.Column(db.Integer, default=100)
    completed_at = db.Column(db.DateTime, default=datetime.utcnow)
