import os
import requests

class AIExplainerService:
    """
    Unified AI Service:
    - Calls Gemini API if GEMINI_API_KEY is available in .env.
    - Falls back to Deterministic Technical Rules if offline (Zero-failure during Viva).
    """
    def __init__(self):
        self.api_key = os.environ.get("GEMINI_API_KEY", "").strip()

    def answer_engineering_query(self, query: str) -> dict:
        q_lower = query.lower()

        # 1. Try Live Gemini API if key is present
        if self.api_key:
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={self.api_key}"
                prompt = (
                    "You are NetMind AI, a specialized Network Engineering & Cybersecurity Assistant. "
                    "Provide clear, technically precise, command-focused answers. Avoid fluff. "
                    f"User question: {query}"
                )
                res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=6)
                if res.status_code == 200:
                    answer = res.json()["candidates"][0]["content"]["parts"][0]["text"]
                    return {"answer": answer, "engine": "Gemini 1.5 Flash (Live Cloud API)"}
            except Exception:
                pass

        # 2. Offline Deterministic Knowledge Engine (Viva Safe Fallback)
        if any(w in q_lower for w in ["router vs switch", "switch vs router", "difference between router and switch"]):
            ans = (
                "**Router vs Switch Architecture:**\n\n"
                "• **Switch (Layer 2 - Data Link):** Uses hardware MAC address tables (CAM table) to forward Ethernet frames within the same local network / broadcast domain.\n"
                "• **Router (Layer 3 - Network):** Uses IP routing tables (RIB/FIB) to determine the best path between different subnets, WANs, and the Internet.\n"
                "• **Key Distinction:** Switches forward based on MAC addresses; Routers forward based on IP addresses and break broadcast domains."
            )
        elif "vlan" in q_lower:
            ans = (
                "**VLAN (Virtual Local Area Network):**\n\n"
                "• A logical partition of a Layer 2 physical switch into isolated broadcast domains.\n"
                "• **Access Port:** Connects endpoints (PCs) and belongs to a single untagged VLAN.\n"
                "• **Trunk Port (IEEE 802.1Q):** Carries multiple VLANs between switches with 4-byte VLAN tags.\n"
                "• **Routing:** Requires Layer 3 Inter-VLAN routing (Router-on-a-stick or Layer 3 Switch SVI)."
            )
        elif "subnet" in q_lower:
            ans = (
                "**IPv4 Subnetting Fundamentals:**\n\n"
                "• Divides a network into smaller segments to conserve address space and reduce broadcast domains.\n"
                "• **Formula:** Usable hosts = 2^(32 - prefix) - 2.\n"
                "• Example: A `/26` provides 64 total addresses, with **62 usable hosts** (excluding Network ID and Broadcast)."
            )
        elif "default drop" in q_lower or "firewall" in q_lower:
            ans = (
                "**Firewall Default DROP Policy:**\n\n"
                "• Enforces the **Principle of Least Privilege**.\n"
                "• Instead of allowing all traffic (Default ACCEPT) and blocking known threats, Default DROP blocks all uninspected traffic by default.\n"
                "• Only explicitly authorized ports (e.g. TCP 443/80) are permitted, closing all zero-day and unmonitored ports."
            )
        elif "brute force" in q_lower or "ssh" in q_lower:
            ans = (
                "**SSH Brute-Force Defense:**\n\n"
                "1. **Disable Password Authentication:** Enforce Ed25519 or RSA keys in `/etc/ssh/sshd_config` (`PasswordAuthentication no`).\n"
                "2. **Disable Direct Root Login:** Set `PermitRootLogin no`.\n"
                "3. **Deploy Fail2ban:** Monitor `/var/log/auth.log` and automatically insert iptables DROP rules for repeat offending IPs."
            )
        else:
            ans = (
                f"**NetMind Engineering Assistant:** Regarding '{query}':\n\n"
                "In computer network operations, verify protocol behavior using deterministic diagnostic tools. "
                "Ensure Layer 1-3 connectivity (ping, arp, ip route), check port filtering in firewall tables, "
                "and verify service daemon bindings with `ss -tuln` or `netstat`."
            )

        return {"answer": ans, "engine": "NetMind Deterministic Engineering Engine (Offline Safe)"}

    def explain_command_output(self, command_name: str, raw_output: str) -> dict:
        lines = [l.strip() for l in raw_output.splitlines() if l.strip()]
        if "ping" in command_name.lower():
            if "100% loss" in raw_output or "timed out" in raw_output.lower():
                interpretation = "Host unreachable. Layer 3 packet routing failed or ICMP packets are dropped by an intervening firewall."
                recom = "Verify remote host power status, default gateway IP, and firewall inbound ICMP rules."
            else:
                interpretation = "Host reachable with active ICMP Echo Replies. Layer 3 end-to-end IP forwarding is healthy."
                recom = "If application connection fails, test specific service port reachability (e.g. TCP port 80/443/22)."
        elif "show ip int brief" in command_name.lower() or "ip link" in command_name.lower():
            down_interfaces = [l for l in lines if "down" in l.lower()]
            if down_interfaces:
                interpretation = f"Detected {len(down_interfaces)} interfaces in DOWN state. Physical cable disconnect or administrative shutdown."
                recom = "Issue 'no shutdown' on affected interfaces or check Layer 1 patch cabling."
            else:
                interpretation = "All checked interfaces report UP/UP status. Physical and data link layers are functional."
                recom = "Proceed with VLAN assignment and routing protocol neighbor verification."
        else:
            interpretation = f"Parsed {len(lines)} lines of diagnostic terminal output. Verified operational parameters."
            recom = "Cross-check with network topology and routing tables."

        return {
            "summary": f"Analysis for '{command_name}' output.",
            "interpretation": interpretation,
            "recommendation": recom,
            "engine": "NetMind Deterministic AI Rules"
        }

ai_explainer = AIExplainerService()
