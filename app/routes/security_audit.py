from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.analyzers.cisco_parser import audit_cisco_configuration
from app.analyzers.firewall_parser import audit_firewall_rules
from app.analyzers.log_parser import parse_ssh_auth_logs
from app.models.analysis import AnalysisJob, Finding
from app.extensions import db

sec_bp = Blueprint("security", __name__)

# 1. Cisco Config Reviewer
@sec_bp.route("/audit/cisco", methods=["GET", "POST"])
@login_required
def cisco_audit():
    result = None
    if request.method == "POST":
        text = request.form.get("config_text", "")
        if "file" in request.files and request.files["file"].filename != "":
            text = request.files["file"].read().decode("utf-8", errors="ignore")

        if text.strip():
            audit = audit_cisco_configuration(text)
            job = AnalysisJob(
                user_id=current_user.id,
                job_type="Cisco Security Audit",
                target_label="Cisco Running-Config",
                status="Critical" if any(f["severity"] == "Critical" for f in audit["findings"]) else ("Warning" if audit["findings"] else "Completed"),
                raw_output=text[:2500],
                ai_summary=f"Analyzed {audit['total_lines']} directives. Detected {audit['total_findings']} security issues.",
                ai_recommendation="Enforce SSH-only on VTY, service password-encryption, and replace enable password with enable secret."
            )
            db.session.add(job)
            db.session.flush()

            for f in audit["findings"]:
                db.session.add(Finding(
                    job_id=job.id,
                    rule_id=f["rule_id"],
                    severity=f["severity"],
                    title=f["title"],
                    description=f["description"],
                    evidence=f["evidence"],
                    recommendation=f["recommendation"]
                ))
            db.session.commit()
            result = {"audit": audit, "job_id": job.id}

    return render_template("engineer/cisco_audit.html", result=result)

# 2. Firewall Rule Checker
@sec_bp.route("/audit/firewall", methods=["GET", "POST"])
@login_required
def firewall_audit():
    result = None
    if request.method == "POST":
        text = request.form.get("rule_text", "")
        if "file" in request.files and request.files["file"].filename != "":
            text = request.files["file"].read().decode("utf-8", errors="ignore")

        if text.strip():
            audit = audit_firewall_rules(text)
            job = AnalysisJob(
                user_id=current_user.id,
                job_type="Firewall Rule Audit",
                target_label="iptables/UFW Rulebase",
                status="Critical" if any(f["severity"] == "Critical" for f in audit["findings"]) else ("Warning" if audit["findings"] else "Completed"),
                raw_output=text[:2500],
                ai_summary=f"Processed {audit['total_rules']} rules. Flagged {audit['total_findings']} risky exposures.",
                ai_recommendation="Change default policy to DROP and restrict open ports (3306, 23, 22) to authorized bastion hosts."
            )
            db.session.add(job)
            db.session.flush()

            for f in audit["findings"]:
                db.session.add(Finding(
                    job_id=job.id,
                    rule_id=f["rule_id"],
                    severity=f["severity"],
                    title=f["title"],
                    description=f["description"],
                    evidence=f["evidence"],
                    recommendation=f["recommendation"]
                ))
            db.session.commit()
            result = {"audit": audit, "job_id": job.id}

    return render_template("engineer/firewall_audit.html", result=result)

# 3. SSH Auth Log Summarizer
@sec_bp.route("/audit/logs", methods=["GET", "POST"])
@login_required
def log_audit():
    result = None
    if request.method == "POST":
        text = request.form.get("log_text", "")
        if "file" in request.files and request.files["file"].filename != "":
            text = request.files["file"].read().decode("utf-8", errors="ignore")

        if text.strip():
            audit = parse_ssh_auth_logs(text)
            job = AnalysisJob(
                user_id=current_user.id,
                job_type="SSH Auth Log Audit",
                target_label="/var/log/auth.log",
                status="Critical" if audit["findings"] else "Completed",
                raw_output=text[:2500],
                ai_summary=f"Processed {audit['total_lines']} auth events. {audit['total_failed_logins']} failed logins across {audit['unique_attacker_ips']} unique IP(s).",
                ai_recommendation="Implement fail2ban and drop offending IPs at perimeter firewall."
            )
            db.session.add(job)
            db.session.flush()

            for f in audit["findings"]:
                db.session.add(Finding(
                    job_id=job.id,
                    rule_id=f["rule_id"],
                    severity=f["severity"],
                    title=f["title"],
                    description=f["description"],
                    evidence=f["evidence"],
                    recommendation=f["recommendation"]
                ))
            db.session.commit()
            result = {"audit": audit, "job_id": job.id}

    return render_template("engineer/log_audit.html", result=result)
