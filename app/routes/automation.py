from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.tools.subnet_calc import calculate_subnet
from app.tools.network_diag import run_ping_test, run_dns_test
from app.tools.command_guard import classify_command_safety
from app.services.ai_explainer import ai_explainer
from app.models.analysis import AnalysisJob
from app.extensions import db

auto_bp = Blueprint("automation", __name__)

# 1. Subnet Calculator
@auto_bp.route("/subnet", methods=["GET", "POST"])
@login_required
def subnet_calc():
    result = None
    if request.method == "POST":
        cidr = request.form.get("cidr", "").strip()
        result = calculate_subnet(cidr)
        if result["success"]:
            job = AnalysisJob(
                user_id=current_user.id,
                job_type="Subnet Calculation",
                target_label=cidr,
                status="Completed",
                raw_output=f"Network: {result['network_address']}\nBroadcast: {result['broadcast_address']}\nMask: {result['netmask']}\nUsable: {result['usable_hosts']} hosts",
                ai_summary=f"Subnet {cidr} evaluated: {result['usable_hosts']} usable host addresses ({result['usable_host_range']}).",
                ai_recommendation=f"Classified as {result['ip_class']} ({'Private RFC 1918' if result['is_private'] else 'Public Routable'})."
            )
            db.session.add(job)
            db.session.commit()
            result["job_id"] = job.id

    return render_template("engineer/subnet_calc.html", result=result)

# 2. Command Output Explainer
@auto_bp.route("/explain-output", methods=["GET", "POST"])
@login_required
def explain_output():
    result = None
    if request.method == "POST":
        cmd_name = request.form.get("command_name", "").strip()
        raw_output = request.form.get("raw_output", "").strip()
        if raw_output:
            analysis = ai_explainer.explain_command_output(cmd_name, raw_output)
            job = AnalysisJob(
                user_id=current_user.id,
                job_type="Output Interpretation",
                target_label=cmd_name or "Console Output",
                status="Completed",
                raw_output=raw_output[:2000],
                ai_summary=analysis["summary"],
                ai_recommendation=analysis["recommendation"]
            )
            db.session.add(job)
            db.session.commit()
            result = {"analysis": analysis, "job_id": job.id, "command_name": cmd_name, "raw": raw_output}

    return render_template("engineer/explain_output.html", result=result)

# 3. Live Diagnostics (Ping / DNS)
@auto_bp.route("/diagnostics", methods=["GET", "POST"])
@login_required
def diagnostics():
    result = None
    if request.method == "POST":
        diag_type = request.form.get("diag_type", "ping")
        target = request.form.get("target", "").strip()

        if diag_type == "ping":
            data = run_ping_test(target)
            raw = data.get("output", "")
            summary = f"Ping {target}: {'Reachable' if data.get('reachable') else 'Unreachable'} ({data.get('packet_loss_pct', 100)}% loss)."
        else:
            data = run_dns_test(target)
            raw = data.get("output", "") or data.get("error", "")
            summary = f"DNS {target}: {len(data.get('records', []))} record(s) resolved in {data.get('timing_ms', 0)} ms."

        job = AnalysisJob(
            user_id=current_user.id,
            job_type=f"Diagnostic ({diag_type.upper()})",
            target_label=target,
            status="Completed" if data.get("success") else "Warning",
            raw_output=raw,
            ai_summary=summary,
            ai_recommendation="Verify default gateway and firewall rules if loss persists."
        )
        db.session.add(job)
        db.session.commit()
        result = {"data": data, "type": diag_type, "target": target, "job_id": job.id, "summary": summary}

    return render_template("engineer/diagnostics.html", result=result)

# 4. Command Helper / Guard
@auto_bp.route("/command-helper", methods=["GET", "POST"])
@login_required
def command_helper():
    result = None
    if request.method == "POST":
        vendor = request.form.get("vendor", "Cisco")
        cmd = request.form.get("command", "")
        if cmd.strip():
            result = classify_command_safety(cmd, vendor)
    return render_template("engineer/command_helper.html", result=result)
