import os
import json
from app import create_app
from app.extensions import db
from app.models.user import User
from app.models.learning import Lesson, Quiz

app = create_app()

def initialize_system():
    with app.app_context():
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        os.makedirs(app.config["REPORT_FOLDER"], exist_ok=True)
        os.makedirs("instance", exist_ok=True)

        db.create_all()

        # Seed default Engineer user
        if not User.query.filter_by(username="admin").first():
            admin = User(username="admin", email="engineer@netmind.io", role="Engineer")
            admin.set_password("admin123")
            db.session.add(admin)

        # Seed Networking and Cybersecurity Lessons
        if Lesson.query.count() == 0:
            # 1. VLAN & Trunking
            l1 = Lesson(
                category="Networking",
                title="VLAN Segmentation & 802.1Q Trunking",
                summary="Isolate broadcast domains at Layer 2 and carry multiple VLANs across single switch links.",
                content=(
                    "Virtual LANs (VLANs) divide physical switches into logical Layer 2 broadcast domains.\n\n"
                    "• Access Ports: Assigned to a single VLAN; carry untagged frames for client PCs.\n"
                    "• Trunk Ports: Carry traffic for multiple VLANs between switches or routers using IEEE 802.1Q tagging.\n"
                    "• Inter-VLAN Routing: Layer 2 switches cannot forward packets between VLANs without a Layer 3 device (Router-on-a-stick or SVI/Layer 3 Switch)."
                ),
                practice_prompt="Try auditing a Cisco running-config with 'switchport mode trunk' and check if native VLAN is configured securely."
            )
            db.session.add(l1)
            db.session.flush()

            q1 = Quiz(
                lesson_id=l1.id,
                question="Which encapsulation protocol standard is used to tag Ethernet frames on a VLAN trunk?",
                options_json=json.dumps([
                    "IEEE 802.1Q",
                    "IEEE 802.3ad",
                    "Cisco ISL Proprietary",
                    "STP 802.1D"
                ]),
                correct_option=0,
                explanation="IEEE 802.1Q is the industry standard for VLAN frame tagging on trunk links."
            )
            db.session.add(q1)

            # 2. Subnetting & CIDR
            l2 = Lesson(
                category="Networking",
                title="IPv4 Subnetting & Host Allocation",
                summary="Master network masks, broadcast addresses, and usable host counts for network planning.",
                content=(
                    "Subnetting splits address spaces using variable length subnet masks (VLSM).\n\n"
                    "• Formula: 2^(Host Bits) - 2 = Usable Hosts (excluding Network ID and Broadcast).\n"
                    "• /30 Subnet: Provides 2 usable hosts, ideal for point-to-point router links.\n"
                    "• /26 Subnet: Divides a Class C /24 into 4 subnets with 62 usable hosts each."
                ),
                practice_prompt="Navigate to our Subnet Calculator tool and calculate the host range for 172.16.10.0/27."
            )
            db.session.add(l2)
            db.session.flush()

            q2 = Quiz(
                lesson_id=l2.id,
                question="How many usable host IP addresses are available in a /28 subnet?",
                options_json=json.dumps([
                    "14 usable hosts (2^4 - 2)",
                    "16 usable hosts",
                    "30 usable hosts",
                    "6 usable hosts"
                ]),
                correct_option=0,
                explanation="32 - 28 = 4 host bits. 2^4 = 16. Subtracting Network and Broadcast gives 14 usable hosts."
            )
            db.session.add(q2)

            # 3. Cybersecurity: SSH Hardening & Brute-Force
            l3 = Lesson(
                category="Cybersecurity",
                title="SSH Hardening & Brute-Force Defense",
                summary="Analyze dictionary attack mechanisms in auth.log and deploy fail2ban & key-based authentication.",
                content=(
                    "SSH (Port 22) is the primary target for automated internet botnets executing dictionary attacks.\n\n"
                    "Defense Best Practices:\n"
                    "1. Disable Root Login: In /etc/ssh/sshd_config, set 'PermitRootLogin no'.\n"
                    "2. Disable Password Auth: Enforce 'PasswordAuthentication no' and mandate Ed25519 or RSA keys.\n"
                    "3. Rate Limiting: Deploy fail2ban or iptables 'recent' module to auto-ban IPs with 5+ failures."
                ),
                practice_prompt="Test our SSH Auth Log Analyzer with a simulated failed password attack log to extract attacker IPs."
            )
            db.session.add(l3)
            db.session.flush()

            q3 = Quiz(
                lesson_id=l3.id,
                question="Which sshd_config setting prevents brute-force password guessing against the superuser account?",
                options_json=json.dumps([
                    "PermitRootLogin no",
                    "X11Forwarding yes",
                    "AllowTCPForwarding no",
                    "Port 2222"
                ]),
                correct_option=0,
                explanation="'PermitRootLogin no' completely prevents direct remote logins as root, even with the correct password."
            )
            db.session.add(q3)

            # 4. Cybersecurity: Firewall Principles & Default DROP
            l4 = Lesson(
                category="Cybersecurity",
                title="Stateful Firewalls & Least Privilege (Default DROP)",
                summary="Why default ACCEPT policies are hazardous and how state tracking protects internal networks.",
                content=(
                    "Firewall security relies on the Principle of Least Privilege.\n\n"
                    "• Default ACCEPT: Everything is permitted unless specifically blocked. A single forgotten port exposes the host.\n"
                    "• Default DROP: All traffic is blocked by default. Only verified services (e.g. TCP 443) are admitted.\n"
                    "• Stateful vs Stateless: Stateful firewalls remember outbound requests and allow the matching inbound replies automatically."
                ),
                practice_prompt="Paste an iptables export into the Firewall Rule Auditor to check for default ACCEPT vulnerabilities."
            )
            db.session.add(l4)
            db.session.flush()

            q4 = Quiz(
                lesson_id=l4.id,
                question="Why is 'Default DROP' considered a mandatory security standard for firewall architectures?",
                options_json=json.dumps([
                    "It follows Least Privilege, guaranteeing uninspected ports remain unreachable",
                    "It increases download speeds",
                    "It replaces the need for IP addressing",
                    "It automatically opens ports 80 and 443"
                ]),
                correct_option=0,
                explanation="Default DROP guarantees that any unconfigured or newly exposed port is inaccessible by default."
            )
            db.session.add(q4)

        db.session.commit()
        print("NetMind AI initialized and seeded successfully.")

if __name__ == "__main__":
    initialize_system()
    app.run(host="127.0.0.1", port=5000, debug=True)
