
import json
import os
from risk_engine import calculate_risk

def process_responses():
    event_file = "logs/events.json"
    response_file = "logs/response_actions.json"

    if not os.path.exists(event_file):
        print("Event file not found")
        return

    responses = []

    with open(event_file, "r") as file:
        for line in file:
            if not line.strip():
                continue

            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue

            event_type = event.get("event_type", "unknown")
            score, level = calculate_risk(event_type)

            if level == "LOW":
                action = "ALLOW"
            elif level == "MEDIUM":
                action = "MONITOR"
            else:
                action = "ISOLATION_RECOMMENDED"

            response = {
                "timestamp": event.get("timestamp"),
                "event_type": event_type,
                "risk_score": score,
                "risk_level": level,
                "response_action": action,
                "mode": "SIMULATION_ONLY"
            }

            responses.append(response)

    with open(response_file, "w") as file:
        json.dump(responses, file, indent=4)

    print("DICTO RESPONSE MANAGEMENT")
    print("-------------------------")

    for response in responses:
        print("Event:", response["event_type"])
        print("Risk:", response["risk_level"])
        print("Score:", response["risk_score"])
        print("Response:", response["response_action"])
        print("-------------------------")

    print("Total processed events:", len(responses))
    print("Response records saved successfully")


if __name__ == "__main__":
    process_responses()
