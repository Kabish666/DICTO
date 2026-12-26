
from datetime import datetime
import json
import os

def collect_event(event_type, description, source="local_simulation"):
    event = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "event_type": event_type,
        "description": description,
        "source": source
    }

    os.makedirs("logs", exist_ok=True)

    with open("logs/events.json", "a") as file:
        file.write(json.dumps(event) + "\n")

    print("Event recorded:", event_type)

if __name__ == "__main__":
    collect_event("normal_access", "User opened the local test application")
    collect_event("failed_login", "Simulated login failed")
    collect_event("decoy_access", "Simulated interaction with a decoy resource")

    print("All test events recorded successfully")
