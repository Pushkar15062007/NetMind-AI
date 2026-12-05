import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable

pdf_path = r"C:\Projects\NetMind-AI\reports\NetMind_AI_vs_General_LLMs_Difference.pdf"
os.makedirs(os.path.dirname(pdf_path), exist_ok=True)

# 0.5-inch margins for a clean single/two-page executive document
doc = SimpleDocTemplate(
    pdf_path,
    pagesize=letter,
    rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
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

sub_style = ParagraphStyle(
    'DocSub',
    parent=styles['Normal'],
    fontSize=9,
    textColor=colors.HexColor('#64748B')
)

h2_style = ParagraphStyle(
    'Heading2',
    parent=styles['Heading2'],
    fontSize=12,
    leading=16,
    textColor=colors.HexColor('#1E293B'),
    fontName='Helvetica-Bold',
    spaceBefore=10,
    spaceAfter=6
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
    fontSize=9,
    leading=12,
    textColor=colors.HexColor('#0F172A'),
    fontName='Helvetica-Bold'
)

story = []

# Title & Header
story.append(Paragraph("NETMIND AI vs. GENERAL-PURPOSE AI", title_style))
story.append(Paragraph("A Technical Comparison: NetMind AI vs. ChatGPT, Claude, and Google Gemini", sub_style))
story.append(Spacer(1, 8))
story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2563EB'), spaceAfter=10))

# Core Differentiator Callout
callout_data = [[
    Paragraph(
        "<b>The Core Difference in One Sentence:</b><br/>"
        "<i>General AI models (ChatGPT, Claude, Gemini) are <b>conversational text predictors</b> that guess answers from training data, "
        "whereas <b>NetMind AI</b> is a <b>deterministic engineering platform</b> that executes real network diagnostic tools, "
        "applies strict rule-based security audits, and uses AI strictly to interpret verified evidence.</i>",
        body_style
    )
]]
callout_table = Table(callout_data, colWidths=[540])
callout_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#EFF6FF')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#3B82F6')),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ('LEFTPADDING', (0,0), (-1,-1), 10),
    ('RIGHTPADDING', (0,0), (-1,-1), 10),
]))
story.append(callout_table)
story.append(Spacer(1, 12))

# Comparison Table
story.append(Paragraph("Point-by-Point Feature & Architectural Comparison", h2_style))

matrix_data = [
    [
        Paragraph("Evaluation Parameter", th_style), 
        Paragraph("General LLMs<br/>(ChatGPT / Claude / Gemini)", th_style), 
        Paragraph("NetMind AI<br/>(Your Engineering Platform)", th_style)
    ],
    [
        Paragraph("<b>Tool Nature</b>", body_style),
        Paragraph("General conversational assistant for general text queries.", body_style),
        Paragraph("Specialized Network Engineering & Cybersecurity Assistant.", body_style)
    ],
    [
        Paragraph("<b>Network Execution</b>", body_style),
        Paragraph("<b>None.</b> Cannot ping an IP, query DNS, or inspect route tables.", body_style),
        Paragraph("<b>Live Execution:</b> Runs sandboxed Ping, DNS, and route commands via Python adapters.", body_style)
    ],
    [
        Paragraph("<b>Subnet Calculation</b>", body_style),
        Paragraph("Prone to arithmetic hallucination on non-standard CIDR (/27, /29, /30).", body_style),
        Paragraph("<b>100% Exact Math:</b> Standard Python <code>ipaddress</code> computes host ranges, broadcast & Cisco wildcard masks.", body_style)
    ],
    [
        Paragraph("<b>Config Security Audits</b>", body_style),
        Paragraph("Outputs loose paragraphs; misses subtle syntax misconfigurations.", body_style),
        Paragraph("<b>Deterministic Parsers:</b> Flags cleartext passwords, Telnet on VTY, and open 0.0.0.0/0 ports with line numbers.", body_style)
    ],
    [
        Paragraph("<b>Log Analysis (auth.log)</b>", body_style),
        Paragraph("Must manually paste text; lacks structured IP-level attack correlation.", body_style),
        Paragraph("<b>Automated Parsing:</b> Groups failed SSH logins by IP, time, and flags brute-force attacks.", body_style)
    ],
    [
        Paragraph("<b>Hallucination Risk</b>", body_style),
        Paragraph("<b>High.</b> Guesses configurations and network states when uncertain.", body_style),
        Paragraph("<b>Zero (0%).</b> Python code provides verified facts; AI only summarizes real evidence.", body_style)
    ],
    [
        Paragraph("<b>Offline Capability</b>", body_style),
        Paragraph("<b>0% (Cloud Only).</b> Fails immediately without internet or paid API tokens.", body_style),
        Paragraph("<b>100% Offline Safe:</b> Built-in deterministic expert engine works completely offline in college labs.", body_style)
    ],
    [
        Paragraph("<b>Report Generation</b>", body_style),
        Paragraph("Unstructured chat history; user must copy and format manually.", body_style),
        Paragraph("<b>One-Click PDF Engine:</b> Generates formal, audit-ready engineering evidence reports via ReportLab.", body_style)
    ],
    [
        Paragraph("<b>Data Privacy</b>", body_style),
        Paragraph("Internal network topologies, configs, and IPs are sent to third-party cloud servers.", body_style),
        Paragraph("<b>100% Local:</b> Data and SQLite database remain strictly on your machine.", body_style)
    ]
]

t = Table(matrix_data, colWidths=[110, 215, 215])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
]))
story.append(t)
story.append(Spacer(1, 12))

# Why NetMind AI Matters
story.append(Paragraph("Key Takeaways for Engineers & Evaluators", h2_style))
points = (
    "<b>1. Real Tools vs. Text Guessing:</b> NetMind AI never asks an AI to 'guess' if a host is alive—it runs an actual ICMP ping.<br/>"
    "<b>2. Evidence-Based Auditing:</b> Every security finding links directly to an exact configuration or log line.<br/>"
    "<b>3. Zero Vendor Lock-in:</b> Functions with or without third-party LLM API keys."
)
story.append(Paragraph(points, body_style))
story.append(Spacer(1, 10))

# Footer
story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#CBD5E1'), spaceBefore=8, spaceAfter=4))
story.append(Paragraph("NetMind AI • TYCS Semester VI Mini Project • Official Difference & Comparison Reference", sub_style))

doc.build(story)
print("ONLY DIFFERENCE PDF CREATED AT: " + pdf_path)
