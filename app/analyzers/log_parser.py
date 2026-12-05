import re
from collections import defaultdict

SSH_FAILED_REGEX = re.compile(
    r"(?P<month>[A-Za-z]+)\s+(?P<day>\d+)\s+(?P<time>\d+:\d+:\d+)\s+(?P<host>[\w.-]+)\s+sshd\[(?P<pid>\d+)\]:\s+Failed\s+password\s+for\s+(invalid\s+user\s+)?(?P<user>\w+)\s+from\s+(?P<ip>[0-9a-fA-F.:]+)\s+port\s+(?P<port>\d+)",
    re.I
)

def parse_ssh_auth_logs(log_text: str) -> dict:
    """
    Parses Linux /var/log/auth.log text.
    Extracts attacker IPs, timestamps, targeted users, and flags brute-force attempts.
    """
    lines = log_text.splitlines()
    failed_by_ip = defaultdict(list)
    targeted_users = defaultdict(int)

    for line in lines:
        m = SSH_FAILED_REGEX.search(line)
        if m:
            d = m.groupdict()
            ip = d["ip"]
            user = d["user"]
            failed_by_ip[ip].append({
                "timestamp": f"{d['month']} {d['day']} {d['time']}",
                "user": user,
                "port": d["port"],
                "raw": line
            })
            targeted_users[user] += 1

    findings = []
    for ip, events in failed_by_ip.items():
        count = len(events)
        if count >= 5:
            findings.append({
                "rule_id": "AUTH-BRUTE-FORCE",
                "severity": "Critical" if count >= 10 else "High",
                "title": f"SSH Brute-Force Attack from {ip} ({count} failed attempts)",
                "description": f"IP {ip} triggered {count} authentication failures targeting usernames: {', '.join(list({e['user'] for e in events})[:5])}.",
                "evidence": "\n".join([e["raw"] for e in events[:3]]),
                "recommendation": f"Add immediate drop rule: 'iptables -A INPUT -s {ip} -j DROP' or deploy fail2ban."
            })

    return {
        "total_lines": len(lines),
        "total_failed_logins": sum(len(e) for e in failed_by_ip.values()),
        "unique_attacker_ips": len(failed_by_ip),
        "targeted_users": dict(sorted(targeted_users.items(), key=lambda x: x[1], reverse=True)[:5]),
        "findings": findings
    }
