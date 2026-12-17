"""Read-only display for recent TheHive alerts in the Sentinels SOC dashboard.

Configuration is provided through environment variables:
  SOC_ALERTS_WEBHOOK_URL  n8n webhook URL
  DASHY_ALERTS_AUTH       Full Authorization header value for the webhook
  SOC_ALERTS_PORT         Optional HTTP port (default: 8090)

Do not commit real webhook URLs, Authorization values, or .env files.
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import json
import os

WEBHOOK_URL = os.environ.get(
    "SOC_ALERTS_WEBHOOK_URL",
    "http://YOUR-SOAR-HOST:5678/webhook/soc-dashboard/alerts",
)
AUTH_HEADER = os.environ.get("DASHY_ALERTS_AUTH", "")
PORT = int(os.environ.get("SOC_ALERTS_PORT", "8090"))


def fetch_alerts():
    if not AUTH_HEADER:
        raise RuntimeError("DASHY_ALERTS_AUTH is not configured")

    request = Request(
        WEBHOOK_URL,
        headers={
            "Authorization": AUTH_HEADER,
            "Accept": "application/json",
        },
    )

    with urlopen(request, timeout=10) as response:
        alerts = json.loads(response.read().decode("utf-8"))

    if not isinstance(alerts, list):
        raise ValueError("Unexpected alert response: expected a JSON list")

    return alerts[:2]


HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Live SOC Alerts</title>
<style>
* { box-sizing: border-box; }
body { margin: 0; padding: 12px; background: transparent; color: #e5e7eb; font-family: Arial, sans-serif; }
.alert-list { display: flex; flex-direction: column; gap: 12px; }
.alert { display: flex; align-items: center; flex-wrap: wrap; gap: 14px; padding: 16px 20px; border-radius: 12px; border-left: 5px solid; background: #202938; box-shadow: 0 4px 12px #0003; }
.severity-1 { border-color: #22c55e; background: linear-gradient(110deg, #14532d, #202938 75%); }
.severity-2 { border-color: #f59e0b; background: linear-gradient(110deg, #78350f, #202938 75%); }
.severity-3 { border-color: #ef4444; background: linear-gradient(110deg, #7f1d1d, #202938 75%); }
.severity-4 { border-color: #dc2626; background: linear-gradient(110deg, #450a0a, #202938 75%); }
.alert-title { flex: 1 1 280px; min-width: 180px; font-weight: bold; color: #fff; }
.field { display: flex; align-items: center; gap: 6px; font-size: 13px; white-space: nowrap; }
.label { color: #cbd5e1; font-weight: bold; }
.pill { padding: 5px 10px; border-radius: 20px; background: #ffffff20; font-size: 12px; font-weight: bold; }
.updated { margin-top: 10px; text-align: right; color: #94a3b8; font-size: 11px; }
.error { color: #fca5a5; padding: 15px; }
@media (max-width: 650px) { .alert { gap: 10px; padding: 13px; } .alert-title { flex-basis: 100%; } }
</style>
</head>
<body>
<div id="alerts" class="alert-list">Loading alerts...</div>
<div id="updated" class="updated"></div>
<script>
const severityNames = {1: "LOW", 2: "MEDIUM", 3: "HIGH", 4: "CRITICAL"};
async function refreshAlerts() {
  const container = document.getElementById("alerts");
  try {
    const response = await fetch("/api/alerts", {cache: "no-store"});
    const data = await response.json();
    if (!response.ok || data.error) throw new Error(data.error || "Unable to load alerts");
    container.replaceChildren();
    if (!data.alerts.length) {
      container.textContent = "No alerts found.";
      return;
    }
    data.alerts.forEach((alert, index) => {
      const severity = Number(alert.severity) || 1;
      const card = document.createElement("div");
      card.className = "alert severity-" + Math.min(4, Math.max(1, severity));
      const title = document.createElement("div");
      title.className = "alert-title";
      title.textContent = (index === 0 ? "LATEST ALERT — " : "PREVIOUS ALERT — ") + (alert.title || "Untitled alert");
      card.appendChild(title);
      function addField(label, value, pill = false) {
        const field = document.createElement("div");
        field.className = "field";
        const name = document.createElement("span");
        name.className = "label";
        name.textContent = label;
        const content = document.createElement("span");
        content.textContent = value ?? "N/A";
        if (pill) content.className = "pill";
        field.append(name, content);
        card.appendChild(field);
      }
      addField("Severity", severityNames[severity] || "UNKNOWN", true);
      addField("Status", alert.status || "N/A", true);
      addField("Source", alert.source || "N/A");
      const date = alert.date ? new Date(Number(alert.date)).toLocaleString() : "N/A";
      addField("Date", date);
      container.appendChild(card);
    });
    document.getElementById("updated").textContent = "Last refreshed: " + new Date().toLocaleTimeString();
  } catch (error) {
    container.replaceChildren();
    const message = document.createElement("div");
    message.className = "error";
    message.textContent = "Alert refresh failed: " + error.message;
    container.appendChild(message);
  }
}
refreshAlerts();
setInterval(refreshAlerts, 30000);
</script>
</body>
</html>"""


class AlertHandler(BaseHTTPRequestHandler):
    def send_response_data(self, status, content, content_type):
        body = content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_response_data(200, HTML_PAGE, "text/html; charset=utf-8")
            return

        if self.path == "/api/alerts":
            try:
                result = json.dumps({"alerts": fetch_alerts()})
                self.send_response_data(200, result, "application/json; charset=utf-8")
            except (HTTPError, URLError, RuntimeError, ValueError, TimeoutError):
                self.send_response_data(
                    502,
                    json.dumps({"error": "Unable to retrieve alerts; check service configuration and n8n connectivity."}),
                    "application/json; charset=utf-8",
                )
            return

        self.send_response_data(404, "Not found", "text/plain; charset=utf-8")

    def log_message(self, fmt, *args):
        print("Alert display:", fmt % args)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", PORT), AlertHandler)
    print(f"SOC Alert Display running on port {PORT}")
    server.serve_forever()
