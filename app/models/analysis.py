from datetime import datetime
from app.extensions import db

class AnalysisJob(db.Model):
    __tablename__ = "analysis_jobs"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    job_type = db.Column(db.String(64), nullable=False)  # Subnet, Ping, DNS, Cisco Audit, Firewall Audit, Auth Log
    target_label = db.Column(db.String(256), nullable=False)
    status = db.Column(db.String(32), default="Completed")  # Completed, Warning, Critical
    raw_output = db.Column(db.Text, nullable=True)
    ai_summary = db.Column(db.Text, nullable=True)
    ai_recommendation = db.Column(db.Text, nullable=True)
    started_at = db.Column(db.DateTime, default=datetime.utcnow)

    findings = db.relationship("Finding", backref="job", cascade="all, delete-orphan", lazy=True)
    reports = db.relationship("Report", backref="job", cascade="all, delete-orphan", lazy=True)

class Finding(db.Model):
    __tablename__ = "findings"

    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.Integer, db.ForeignKey("analysis_jobs.id"), nullable=False)
    rule_id = db.Column(db.String(64), nullable=False)
    severity = db.Column(db.String(32), nullable=False)  # Critical, High, Medium, Low
    title = db.Column(db.String(256), nullable=False)
    description = db.Column(db.Text, nullable=False)
    evidence = db.Column(db.Text, nullable=True)
    recommendation = db.Column(db.Text, nullable=True)

class Report(db.Model):
    __tablename__ = "reports"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey("analysis_jobs.id"), nullable=False)
    file_path = db.Column(db.String(512), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
