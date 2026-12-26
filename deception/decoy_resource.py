
import json
import os
from datetime import datetime

def create_decoy():
    os.makedirs("deception", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    decoy_data = {
        "resource_name": "DICTO-DECOY-DOCUMENT",
        "asset_tag": "DECOY-001",
        "description": "Simulated confidential project inventory",
        "notice": "Local training resource. Contains no real secrets."
    }

    with open("deception/decoy_resource.json", "w") as file:
        json.dump(decoy_data, file, indent=4)

    print("Decoy resource created successfully")


def simulate_decoy_access():
    with open("deception/decoy_resource.json", "r") as file:
        resource = json.load(file)

    print("\nDICTO DECOY RESOURCE")
    print("--------------------")
    print("Resource:", resource["resource_name"])
    print("Asset Tag:", resource["asset_tag"])
    print("Description:", resource["description"])

    event = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "event_type": "decoy_access",
        "description": "Simulated access to local decoy resource",
        "source": "local_simulation"
    }

    with open("logs/events.json", "a") as file:
        file.write(json.dumps(event) + "\n")

    print("\nDICTO ALERT: Decoy interaction recorded!")


if __name__ == "__main__":
    create_decoy()
    simulate_decoy_access()

