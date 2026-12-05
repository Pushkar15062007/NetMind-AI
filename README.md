# NetMind AI — Intelligent Network Engineering & Security Assistant

**Academic Level:** TYCS (Third Year Computer Science) Semester VI Mini Project  
**Author:** Rushikesh  
**Tech Stack:** Python 3, Flask, SQLite, SQLAlchemy, Bootstrap 5, ReportLab, Deterministic Parsers  

---

## 📌 Project Overview
NetMind AI is a web-based educational and diagnostic platform tailored for Computer Science and Network Engineering students. Rather than relying on ungrounded AI chatbots that invent details, NetMind AI combines **deterministic Python diagnostic adapters and regex rule engines** with an **AI explanation and guidance layer**.

### Core Modules:
1. **Interactive Dashboard:** Live counts of executed diagnostic jobs, severity-rated security findings, and lesson completion metrics calculated strictly from SQLite.
2. **Network Troubleshooter:** Safe, bounded diagnostics (Ping, DNS Lookup, Route Table Inspection) with shell-injection prevention and automated AI interpretations.
3. **Cisco IOS Config Auditor:** Deterministic parser checking for plaintext passwords, Telnet on VTY lines, missing `enable secret`, well-known SNMP community strings, and overly permissive `permit any any` ACLs.
4. **Firewall Rule Auditor:** Review of Linux iptables/UFW rule exports to catch default `ACCEPT` policies and dangerous open ports (`0.0.0.0/0` exposure for SSH, MySQL, Postgres, Telnet).
5. **SSH Authentication Log Analyzer:** Parser for `/var/log/auth.log` that groups failed login attempts by IP, flags brute-force attacks, and extracts raw evidence lines.
6. **Academic Learning Hub & Quizzes:** Curated lessons mapped to the TYCS Semester VI syllabus (VLANs, Subnetting, Stateful Firewalls) with graded multiple-choice quizzes.
7. **Automated PDF Report Generator:** One-click generation of professional engineering audit reports via ReportLab with timestamps, findings, evidence, and remediation advice.
8. **Command Assistant:** Safe CLI exploration explaining command purposes and risks without executing them.

---

## 🚀 Quick Setup & Installation

### 1. Prerequisites
- Python 3.10+ installed
- Windows / Linux environment

### 2. Activate Virtual Environment & Install Dependencies
```powershell
cd C:\Projects\NetMind-AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Initialize Database & Run
```powershell
python run.py
```

### 4. Access Platform
Open your browser and navigate to:
```
http://127.0.0.1:5000
```
- **Default Username:** `admin`
- **Default Password:** `admin123`
*(You can also register new accounts with Student, Network Operator, or Security Reviewer roles)*

---

## 🛡️ Security & Responsible-Use Guardrails
- **Zero Raw Shell Injections:** All diagnostic inputs are validated with strict regex allowlists.
- **Bounded Execution:** Diagnostics run with 5-second subprocess timeouts.
- **Privacy First:** Uploaded configuration and log files are processed in private memory and bounded in size.
- **Deterministic Truth:** AI never hallucinates measurements; it interprets actual captured terminal outputs.
