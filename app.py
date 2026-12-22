from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime
from pathlib import Path
from collections import Counter
import json

# Patriot Cyber Monitor
# Developed by Sheikhah Faisal Alsubaie

events = [
    {"type": "Login Success", "severity": "LOW"},
    {"type": "Failed Login", "severity": "MEDIUM"},
    {"type": "Repeated Login Failures", "severity": "HIGH"},
    {"type": "Unauthorized Access", "severity": "CRITICAL"},
    {"type": "File Modification", "severity": "MEDIUM"},
    {"type": "System Startup", "severity": "LOW"}
]

def analyze_events():
    return [
        event for event in events
        if event["severity"] in ["HIGH", "CRITICAL"]
    ]

def get_statistics():
    severity = Counter(event["severity"] for event in events)
    alerts = analyze_events()

    return {
        "project": "Patriot Cyber Monitor ",
        "mode": "Simulation",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_events": len(events),
        "total_alerts": len(alerts),
        "critical": severity["CRITICAL"],
        "high": severity["HIGH"],
        "medium": severity["MEDIUM"],
        "low": severity["LOW"],
        "events": events,
        "alerts": alerts
    }

class SentinelServer(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/api/events":
            data = json.dumps(get_statistics()).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(data)

        elif self.path in ["/", "/dashboard.html"]:
            file_path = Path(__file__).parent / "dashboard.html"

            if not file_path.exists():
                self.send_error(404, "Dashboard not found")
                return

            content = file_path.read_bytes()

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(content)

        else:
            self.send_error(404)

if __name__ == "__main__":

    server = HTTPServer(("0.0.0.0", 8000), SentinelServer)

    print("=" * 55)
    print("           Patriot Cyber Monitor ")
    print("       Security Operations Platform")
    print("=" * 55)
    print("Status: Server Running")
    print("Mode: Simulation")
    print("Dashboard: http://127.0.0.1:8000")
    print("API: http://127.0.0.1:8000/api/events")
    print("Developed by Sheikhah Faisal Alsubaie")
    print("=" * 55)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()
