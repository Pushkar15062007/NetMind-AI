from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.models.learning import Lesson, Quiz, LessonProgress
from app.extensions import db
import json

tut_bp = Blueprint("tutorials", __name__)

@tut_bp.route("/tutorials")
@login_required
def hub():
    lessons = Lesson.query.all()
    user_prog = {p.lesson_id: p for p in LessonProgress.query.filter_by(user_id=current_user.id).all()}
    return render_template("student/hub.html", lessons=lessons, progress=user_prog)

@tut_bp.route("/tutorials/<int:lesson_id>", methods=["GET", "POST"])
@login_required
def view_topic(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    quiz = Quiz.query.filter_by(lesson_id=lesson.id).first()
    options = json.loads(quiz.options_json) if quiz else []
    feedback = None

    if request.method == "POST" and quiz:
        choice = int(request.form.get("selected_option", -1))
        is_ok = (choice == quiz.correct_option)
        feedback = {
            "is_correct": is_ok,
            "chosen": choice,
            "correct": quiz.correct_option,
            "explanation": quiz.explanation
        }
        prog = LessonProgress.query.filter_by(user_id=current_user.id, lesson_id=lesson.id).first()
        if not prog:
            prog = LessonProgress(user_id=current_user.id, lesson_id=lesson.id, score=100 if is_ok else 50)
            db.session.add(prog)
        else:
            prog.score = 100 if is_ok else 50
        db.session.commit()

    return render_template("student/lesson_detail.html", lesson=lesson, quiz=quiz, options=options, feedback=feedback)
