import re

def audit_cisco_configuration(config_text: str) -> dict:
    """
    Deterministic rule-based audit for Cisco IOS configs.
    Flags:
    - Plaintext passwords (missing 'service password-encryption')
    - Weak 'enable password' instead of 'enable secret'
    - Telnet allowed on VTY lines
    - Default SNMP community strings ('public'/'private')
    - Broad 'permit ip any any' ACLs
    """
    findings = []
    lines = [l.strip() for l in config_text.splitlines() if l.strip() and not l.strip().startswith("!")]

    if not any("service password-encryption" in l for l in lines):
        findings.append({
            "rule_id": "CISCO-SEC-01",
            "severity": "High",
            "title": "Plaintext Passwords Stored (No Password Encryption)",
            "description": "Missing 'service password-encryption' allows local passwords to appear in cleartext in running-config.",
            "evidence": "Missing global directive: service password-encryption",
            "recommendation": "Configure 'service password-encryption' globally."
        })

    has_secret = any(l.startswith("enable secret") for l in lines)
    has_pass = any(l.startswith("enable password") for l in lines)
    if has_pass and not has_secret:
        findings.append({
            "rule_id": "CISCO-SEC-02",
            "severity": "Critical",
            "title": "Weak Enable Password Configured",
            "description": "'enable password' utilizes reversible Type-7 encryption. Modern networks require 'enable secret' (MD5/SHA-256).",
            "evidence": [l for l in lines if l.startswith("enable password")][0],
            "recommendation": "Remove 'enable password' and configure 'enable secret <strong-password>'."
        })
    elif not has_secret and not has_pass:
        findings.append({
            "rule_id": "CISCO-SEC-03",
            "severity": "Critical",
            "title": "No Privileged EXEC Secret Set",
            "description": "Anyone gaining access can enter privileged mode (#) without secondary credential verification.",
            "evidence": "No enable secret statement present.",
            "recommendation": "Configure 'enable secret <strong-pass>'."
        })

    vty_block = False
    vty_lines = []
    for l in lines:
        if l.startswith("line vty"):
            vty_block = True
        elif vty_block and (l.startswith("line ") or l.startswith("interface") or l.startswith("router")):
            vty_block = False
        elif vty_block:
            vty_lines.append(l)

    if any("transport input all" in v or "transport input telnet" in v for v in vty_lines) or (vty_block and not any("transport input ssh" in v for v in vty_lines)):
        findings.append({
            "rule_id": "CISCO-SEC-04",
            "severity": "High",
            "title": "Insecure Management Access (Telnet Permitted on VTY)",
            "description": "Telnet transmits admin credentials unencrypted across the wire. SSH should be strictly mandated.",
            "evidence": ", ".join([v for v in vty_lines if "transport" in v]) or "Default VTY behavior",
            "recommendation": "Under 'line vty 0 4', configure 'transport input ssh'."
        })

    snmp_matches = [l for l in lines if re.search(r"snmp-server\s+community\s+(public|private)", l, re.I)]
    if snmp_matches:
        findings.append({
            "rule_id": "CISCO-SEC-05",
            "severity": "High",
            "title": "Default/Well-Known SNMP Community String",
            "description": "Standard community strings ('public'/'private') allow attackers to enumerate or reconfigure network devices.",
            "evidence": snmp_matches[0],
            "recommendation": "Configure a high-entropy community string or transition to SNMPv3 with auth and priv."
        })

    acl_any = [l for l in lines if re.search(r"access-list\s+.*permit\s+(ip|tcp|udp)\s+any\s+any", l, re.I)]
    if acl_any:
        findings.append({
            "rule_id": "CISCO-SEC-06",
            "severity": "Medium",
            "title": "Permissive Access-List ('permit any any')",
            "description": "Access-list permits all traffic unconditionally, defeating the purpose of network segregation.",
            "evidence": acl_any[0],
            "recommendation": "Specify restrictive source/destination CIDRs and explicit destination service ports."
        })

    return {
        "total_lines": len(lines),
        "total_findings": len(findings),
        "findings": findings
    }
