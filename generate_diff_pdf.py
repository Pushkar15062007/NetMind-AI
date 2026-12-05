import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable

pdf_path = r"C:\Projects\NetMind-AI\reports\NetMind_AI_vs_General_LLMs_Viva_Guide.pdf"
os.makedirs(os.path.dirname(pdf_path), exist_ok=True)

doc = SimpleDocTemplate(
    pdf_path,
    pagesize=letter,
    rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'DocTitle',
    parent=styles['Heading1'],
    fontSize=16,
    leading=20,
    textColor=colors.HexColor('#0F172A'),
    fontName='Helvetica-Bold'
)

sub_style = ParagraphStyle(
    'DocSub',
    parent=styles['Normal'],
    fontSize=9,
    textColor=colors.HexColor('#475569')
)

h2_style = ParagraphStyle(
    'Heading2',
    parent=styles['Heading2'],
    fontSize=11,
    leading=14,
    textColor=colors.HexColor('#1E293B'),
    fontName='Helvetica-Bold',
    spaceBefore=8,
    spaceAfter=4
)

body_style = ParagraphStyle(
    'Body',
    parent=styles['Normal'],
    fontSize=8.5,
    leading=12,
    textColor=colors.HexColor('#334155')
)

th_style = ParagraphStyle(
    'TableHeader',
    parent=styles['Normal'],
    fontSize=8.5,
    leading=11,
    textColor=colors.HexColor('#0F172A'),
    fontName='Helvetica-Bold'
)

story = []

# Title Section
story.append(Paragraph("NETMIND AI vs. GENERAL LLMs (ChatGPT / Claude / Gemini)", title_style))
story.append(Paragraph("Technical Differentiation, Architecture Matrix & Viva Defense Guide | TYCS Sem VI", sub_style))
story.append(Spacer(1, 8))
story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2563EB'), spaceAfter=8))

# Executive Summary
story.append(Paragraph("Executive Summary", h2_style))
summary_text = (
    "General-purpose Large Language Models (LLMs) such as OpenAI ChatGPT, Anthropic Claude, and Google Gemini "
    "are statistical text-prediction engines without active networking hooks or deterministic math guarantees. "
    "<b>NetMind AI</b> bridges this gap by marrying an <b>AI explanation layer</b> with "
    "<b>deterministic Python diagnostic adapters, regex security parsers, local SQLite state tracking, and downloadable PDF reports</b>."
)
story.append(Paragraph(summary_text, body_style))
story.append(Spacer(1, 8))

# Comparison Table
story.append(Paragraph("Comprehensive Architectural Matrix", h2_style))

matrix_data = [
    [Paragraph("Dimension", th_style), 
     Paragraph("General LLMs (ChatGPT / Claude / Gemini)", th_style), 
     Paragraph("NetMind AI (Engineering Platform)", th_style)],
    
    [Paragraph("<b>Core Role</b>", body_style),
     Paragraph("General text prediction and conversation.", body_style),
     Paragraph("Dedicated network automation and security auditing workspace.", body_style)],

    [Paragraph("<b>Source of Truth</b>", body_style),
     Paragraph("Probabilistic text generation; prone to hallucinations.", body_style),
     Paragraph("<b>Empirical Evidence:</b> Actual socket calls, ping tests, and regex verified config lines.", body_style)],

    [Paragraph("<b>Diagnostics</b>", body_style),
     Paragraph("Cannot ping hosts, resolve DNS, or inspect route tables.", body_style),
     Paragraph("<b>Active & Sandboxed:</b> Python adapters run bounded ping, DNS, and route commands safely.", body_style)],

    [Paragraph("<b>Subnetting</b>", body_style),
     Paragraph("Prone to calculation errors on non-standard CIDR (/27, /29).", body_style),
     Paragraph("<b>Deterministic Math:</b> Python standard <code>ipaddress</code> computes exact host ranges and Cisco wildcards.", body_style)],

    [Paragraph("<b>Config Audits</b>", body_style),
     Paragraph("Returns unstructured prose requiring manual reading.", body_style),
     Paragraph("<b>Structured Findings:</b> Categorized by Severity (Critical/High), exact code line, and remediation.", body_style)],

    [Paragraph("<b>Offline Reliability</b>", body_style),
     Paragraph("0% (Fails without internet or paid API quotas).", body_style),
     Paragraph("<b>100% Offline Capable:</b> Built-in expert rule fallback ensures zero viva failures during network drops.", body_style)],

    [Paragraph("<b>Documentation</b>", body_style),
     Paragraph("Unstructured chat history; manual copy-pasting required.", body_style),
     Paragraph("<b>Automated PDF Engine:</b> ReportLab generates formal, timestamped technical reports.", body_style)],

    [Paragraph("<b>Data Privacy</b>", body_style),
     Paragraph("Confidential router configs and internal IPs sent to external cloud servers.", body_style),
     Paragraph("<b>Local & Private:</b> SQLite storage and local execution guarantee no sensitive data leakage.", body_style)]
]

t = Table(matrix_data, colWidths=[90, 220, 230])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#E2E8F0')),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
]))
story.append(t)
story.append(Spacer(1, 10))

# Viva Defense Script
story.append(Paragraph("Definitive Viva Defense Answers", h2_style))

q1 = (
    "<b>Examiner Question:</b> <i>'Why did you build NetMind AI when ChatGPT already exists?'</i><br/>"
    "<b>Candidate Answer:</b> \"Examiner sir, ChatGPT predicts what a solution sounds like; NetMind AI verifies what the network actually is. "
    "ChatGPT cannot execute ping or DNS diagnostics, hallucinating subnet ranges on edge cases, and provides no verifiable evidence. "
    "NetMind AI employs Python to gather empirical evidence, executes deterministic checks for security flaws, uses AI purely as an explanation layer, "
    "and functions completely offline without vendor lock-in.\""
)
story.append(Paragraph(q1, body_style))
story.append(Spacer(1, 6))

q2 = (
    "<b>Examiner Question:</b> <i>'What is your project core architectural principle?'</i><br/>"
    "<b>Candidate Answer:</b> \"Strict separation between measurement and interpretation. "
    "Python tools measure, regex rules detect known vulnerabilities, AI explains the evidence in plain language, and the human engineer "
    "approves any modification. The AI is never allowed to execute arbitrary shell commands or invent measurements.\""
)
story.append(Paragraph(q2, body_style))
story.append(Spacer(1, 8))

story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#94A3B8'), spaceBefore=6, spaceAfter=4))
story.append(Paragraph("TYCS Semester VI Mini Project Examination Defense • NetMind AI Platform", sub_style))

doc.build(story)
print("PDF CREATED SUCCESSFULLY at: " + pdf_path)
