
import json
import os
from risk_engine import calculate_risk

def generate_alerts():
    event_file = "logs/events.json"
    alert_file = "logs/alerts.json"

    if not os.path.exists(event_file):
        print("Event log not found")
        return

    alerts = []

    with open(event_file, "r") as file:
        for line in file:
            if not line.strip():
                continue

            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                print("Skipping invalid event record")
                continue

            event_type = event.get("event_type", "unknown")

            score, level = calculate_risk(event_type)

            if level in ["MEDIUM", "HIGH"]:
                alert = {
                    "timestamp": event.get("timestamp"),
                    "event_type": event_type,
                    "risk_score": score,
                    "risk_level": level,
                    "message": "Suspicious activity detected"
                }

                alerts.append(alert)

    os.makedirs("logs", exist_ok=True)

    with open(alert_file, "w") as file:
        json.dump(alerts, file, indent=4)

    print("DICTO ALERT MONITOR")
    print("-------------------")
    print("Total alerts:", len(alerts))

    for alert in alerts:
        print("Event:", alert["event_type"])
        print("Risk:", alert["risk_level"])
        print("Score:", alert["risk_score"])
        print("-------------------")

    print("Alerts saved to:", alert_file)


if __name__ == "__main__":
    generate_alerts()
