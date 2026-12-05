import re

def audit_firewall_rules(rule_text: str) -> dict:
    """
    Deterministic audit of iptables / UFW exports.
    Flags:
    - Default ACCEPT policy on INPUT/FORWARD
    - Critical services (Telnet 23, MySQL 3306, Postgres 5432, RDP 3389, SSH 22) exposed to 0.0.0.0/0
    """
    findings = []
    lines = [l.strip() for l in rule_text.splitlines() if l.strip() and not l.strip().startswith("#")]

    for l in lines:
        if re.search(r"Chain\s+(INPUT|FORWARD)\s+\(policy\s+ACCEPT\)", l, re.I):
            findings.append({
                "rule_id": "FW-RULE-01",
                "severity": "Critical",
                "title": f"Insecure Default Policy: {l.split()[1]} ACCEPT",
                "description": "Firewall accepts all ingress traffic by default unless explicitly dropped. Recommended standard is Default DROP.",
                "evidence": l,
                "recommendation": f"Configure default DROP policy: 'iptables -P {l.split()[1]} DROP'."
            })

    exposed_ports = {
        23: ("Telnet", "Critical"),
        3306: ("MySQL Database", "Critical"),
        5432: ("PostgreSQL Database", "Critical"),
        3389: ("RDP Remote Desktop", "High"),
        21: ("FTP Plaintext", "High"),
        22: ("SSH Administration", "Medium")
    }

    for l in lines:
        for port, (service, sev) in exposed_ports.items():
            pattern = rf"(dpt:{port}\b|dport\s+{port}\b|:{port}\b|port\s+{port}\b)"
            if re.search(pattern, l, re.I):
                if "0.0.0.0/0" in l or "anywhere" in l.lower() or "any" in l.lower():
                    findings.append({
                        "rule_id": f"FW-PORT-{port}",
                        "severity": sev,
                        "title": f"Broad External Exposure for {service} (Port {port})",
                        "description": f"Port {port} ({service}) is accessible from any external host (0.0.0.0/0), risking brute-force and direct exploitation.",
                        "evidence": l,
                        "recommendation": f"Restrict port {port} to authorized management subnets or VPN tunnels only."
                    })

    return {
        "total_rules": len(lines),
        "total_findings": len(findings),
        "findings": findings
    }
