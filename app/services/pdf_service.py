import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable

def generate_evidence_pdf(job, user, output_path: str):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#0F172A'),
        fontName='Helvetica-Bold'
    )
    subtitle_style = ParagraphStyle(
        'DocSub',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#475569')
    )
    h2_style = ParagraphStyle(
        'Heading2',
        parent=styles['Heading2'],
        fontSize=12,
        leading=15,
        textColor=colors.HexColor('#1E293B'),
        fontName='Helvetica-Bold',
        spaceBefore=10,
        spaceAfter=5
    )
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#334155')
    )
    code_style = ParagraphStyle(
        'CodeSnippet',
        parent=styles['Normal'],
        fontSize=8,
        leading=11,
        fontName='Courier',
        textColor=colors.HexColor('#F8FAFC')
    )

    story = []
    story.append(Paragraph("NETMIND AI — NETWORK AUDIT & AUTOMATION REPORT", title_style))
    story.append(Paragraph("Automated Engineering Evidence & Deterministic Security Findings", subtitle_style))
    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2563EB'), spaceAfter=12))

    meta = [
        [Paragraph("<b>Job ID:</b>", body_style), Paragraph(f"#{job.id}", body_style),
         Paragraph("<b>Timestamp:</b>", body_style), Paragraph(job.started_at.strftime("%Y-%m-%d %H:%M:%S UTC"), body_style)],
        [Paragraph("<b>Task:</b>", body_style), Paragraph(job.job_type, body_style),
         Paragraph("<b>Target Scope:</b>", body_style), Paragraph(job.target_label, body_style)],
        [Paragraph("<b>Engineer:</b>", body_style), Paragraph(user.username, body_style),
         Paragraph("<b>Status:</b>", body_style), Paragraph(job.status, body_style)]
    ]
    t = Table(meta, colWidths=[80, 180, 90, 180])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t)
    story.append(Spacer(1, 14))

    story.append(Paragraph("Engineer Summary & AI Interpretation", h2_style))
    story.append(Paragraph(job.ai_summary or "Execution completed.", body_style))
    story.append(Spacer(1, 6))

    if job.ai_recommendation:
        story.append(Paragraph(f"<b>Recommended Action:</b> {job.ai_recommendation}", body_style))
        story.append(Spacer(1, 10))

    if job.findings:
        story.append(Paragraph(f"Security Findings & Anomalies ({len(job.findings)})", h2_style))
        f_rows = [[
            Paragraph("<b>Rule</b>", body_style),
            Paragraph("<b>Severity</b>", body_style),
            Paragraph("<b>Finding & Evidence</b>", body_style),
            Paragraph("<b>Remediation</b>", body_style)
        ]]
        for f in job.findings:
            sev_col = "#DC2626" if f.severity in ["Critical", "High"] else "#D97706"
            f_rows.append([
                Paragraph(f.rule_id, body_style),
                Paragraph(f"<font color='{sev_col}'><b>{f.severity}</b></font>", body_style),
                Paragraph(f"<b>{f.title}</b><br/><font color='#64748B'>{f.description}</font><br/><code>{f.evidence or ''}</code>", body_style),
                Paragraph(f.recommendation or "Review setting.", body_style)
            ])
        ft = Table(f_rows, colWidths=[70, 65, 230, 165])
        ft.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#E2E8F0')),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(ft)
        story.append(Spacer(1, 14))

    if job.raw_output:
        story.append(Paragraph("Technical Output / Configuration Snippet", h2_style))
        clean_raw = job.raw_output[:1600].replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>")
        raw_box = Table([[Paragraph(f"<code>{clean_raw}</code>", code_style)]], colWidths=[530])
        raw_box.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#0F172A')),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(raw_box)
        story.append(Spacer(1, 12))

    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#94A3B8'), spaceBefore=8, spaceAfter=6))
    story.append(Paragraph("<b>Notice:</b> Generated by NetMind AI for authorized network and security engineering evaluation. Read-only diagnostic verification.", subtitle_style))

    doc.build(story)
    return output_path
