from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.analysis import AnalysisJob, Finding
from app.models.learning import LessonProgress

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/")
@dashboard_bp.route("/dashboard")
@login_required
def index():
    jobs = AnalysisJob.query.filter_by(user_id=current_user.id).order_by(AnalysisJob.started_at.desc()).limit(6).all()
    total_jobs = AnalysisJob.query.filter_by(user_id=current_user.id).count()

    job_ids = [j.id for j in AnalysisJob.query.filter_by(user_id=current_user.id).all()]
    total_findings = Finding.query.filter(Finding.job_id.in_(job_ids)).count() if job_ids else 0
    critical_findings = Finding.query.filter(Finding.job_id.in_(job_ids), Finding.severity == "Critical").count() if job_ids else 0
    lessons_done = LessonProgress.query.filter_by(user_id=current_user.id).count()

    return render_template(
        "dashboard.html",
        recent_jobs=jobs,
        total_jobs=total_jobs,
        total_findings=total_findings,
        critical_findings=critical_findings,
        lessons_done=lessons_done
    )
