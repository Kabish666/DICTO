
import json
import os

def detect_events():
    file_path = "logs/events.json"

    if not os.path.exists(file_path):
        print("Event log not found")
        return

    with open(file_path, "r") as file:
        events = [json.loads(line) for line in file if line.strip()]

    print("DICTO THREAT DETECTION")
    print("---------------------")

    for event in events:
        event_type = event["event_type"]

        if event_type == "normal_access":
            result = "NORMAL"

        elif event_type == "failed_login":
            result = "SUSPICIOUS"

        elif event_type == "decoy_access":
            result = "HIGH RISK"

        else:
            result = "UNKNOWN"

        print("Event:", event_type)
        print("Result:", result)
        print("---------------------")

if __name__ == "__main__":
    detect_events()
