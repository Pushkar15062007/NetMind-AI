import subprocess
import platform
import socket
import time
import re

SAFE_TARGET_REGEX = re.compile(r"^[a-zA-Z0-9.-]+$")

def run_ping_test(target: str, count: int = 4, timeout_sec: int = 4) -> dict:
    target = target.strip()
    if not SAFE_TARGET_REGEX.match(target):
        return {"success": False, "error": "Invalid hostname/IP specified.", "output": ""}

    param = "-n" if platform.system().lower() == "windows" else "-c"
    timeout_param = "-w" if platform.system().lower() == "windows" else "-W"
    timeout_val = str(timeout_sec * 1000) if platform.system().lower() == "windows" else str(timeout_sec)

    cmd = ["ping", param, str(count), timeout_param, timeout_val, target]
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout_sec + 2)
        loss_match = re.search(r"(\d+)%\s*(loss|packet loss)", res.stdout, re.IGNORECASE)
        loss = int(loss_match.group(1)) if loss_match else (0 if res.returncode == 0 else 100)
        
        return {
            "success": res.returncode == 0,
            "target": target,
            "output": res.stdout,
            "packet_loss_pct": loss,
            "reachable": res.returncode == 0 and loss < 100
        }
    except Exception as e:
        return {"success": False, "target": target, "error": str(e), "output": ""}

def run_dns_test(domain: str) -> dict:
    target = domain.strip()
    if not SAFE_TARGET_REGEX.match(target):
        return {"success": False, "error": "Invalid domain name.", "records": []}

    t0 = time.time()
    records = []
    try:
        addr_info = socket.getaddrinfo(target, None)
        seen = set()
        for item in addr_info:
            ip = item[4][0]
            if ip not in seen:
                seen.add(ip)
                records.append({"type": "AAAA" if ":" in ip else "A", "ip": ip})
        elapsed = round((time.time() - t0) * 1000, 2)
        return {
            "success": True,
            "target": target,
            "records": records,
            "timing_ms": elapsed,
            "output": f"Resolved {target} in {elapsed} ms into {len(records)} IP record(s)."
        }
    except Exception as e:
        return {"success": False, "target": target, "error": str(e), "records": []}
