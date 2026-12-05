def classify_command_safety(command: str, os_vendor: str = "Cisco") -> dict:
    cmd_clean = command.strip()
    cmd_lower = cmd_clean.lower()

    risk_level = "Low (Safe Read-Only)"
    purpose = "Information gathering & diagnostic"
    expected = "Table/Output display without modifying running state."

    if any(k in cmd_lower for k in ["erase", "reload", "reboot", "shutdown", "rm -rf", "drop", "write erase"]):
        risk_level = "CRITICAL (Disruptive / Destructive)"
        purpose = "System reload or complete configuration deletion"
        expected = "Device restart, packet drop, or loss of management access."
    elif any(k in cmd_lower for k in ["conf t", "configure terminal", "iptables -f", "no ", "default"]):
        risk_level = "High (Configuration Modification)"
        purpose = "State or routing/firewall policy alteration"
        expected = "Modifies active routing tables or security filters."

    return {
        "command": cmd_clean,
        "os_vendor": os_vendor,
        "risk_level": risk_level,
        "purpose": purpose,
        "expected_behavior": expected
    }
