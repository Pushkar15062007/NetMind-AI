import os
from flask import Blueprint, send_file
from flask_login import login_required, current_user
from app.models.analysis import AnalysisJob
from app.services.pdf_service import generate_evidence_pdf

rep_bp = Blueprint("reports", __name__)

@rep_bp.route("/report/<int:job_id>")
@login_required
def export_pdf(job_id):
    job = AnalysisJob.query.filter_by(id=job_id, user_id=current_user.id).first_or_404()
    pdf_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "reports"))
    out_file = os.path.join(pdf_dir, f"NetMind_Audit_Job_{job.id}.pdf")

    generate_evidence_pdf(job, current_user, out_file)
    return send_file(out_file, as_attachment=True, download_name=f"NetMind_Audit_Job_{job.id}.pdf")
