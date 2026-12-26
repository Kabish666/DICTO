
import json
import os

from risk_engine import calculate_risk
from ml_detector import predict_event


def run_dicto():
    file_path = "logs/events.json"

    if not os.path.exists(file_path):
        print("No event log found")
        return

    with open(file_path, "r") as file:
        events = [json.loads(line) for line in file if line.strip()]

    failed_count = sum(
        1 for event in events
        if event["event_type"] == "failed_login"
    )

    print("========== DICTO SYSTEM ==========")
    print("Total events:", len(events))

    for event in events:
        event_type = event["event_type"]

        if event_type == "normal_access":
            rule_result = "NORMAL"

        elif event_type == "failed_login":
            rule_result = "SUSPICIOUS"

        elif event_type == "decoy_access":
            rule_result = "HIGH RISK"

        else:
            rule_result = "UNKNOWN"

        unusual_access = 0
        decoy_access = int(event_type == "decoy_access")

        ml_result = predict_event(
            failed_count,
            unusual_access,
            decoy_access,
            len(events)
        )

        risk_score, risk_level = calculate_risk(event_type)

        if rule_result == "HIGH RISK":
            final_result = "HIGH RISK"
        elif rule_result == "SUSPICIOUS" or ml_result == "SUSPICIOUS":
            final_result = "SUSPICIOUS"
        else:
            final_result = rule_result

        print("\nEvent:", event_type)
        print("Rule Detection:", rule_result)
        print("ML Detection:", ml_result)
        print("Final Detection:", final_result)
        print("Risk Score:", risk_score)
        print("Risk Level:", risk_level)
        print("----------------------------------")


if __name__ == "__main__":
    run_dicto()
