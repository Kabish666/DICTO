
import json
import os
from datetime import datetime, timedelta

from risk_engine import calculate_risk
from ml_detector import predict_event

WINDOW_MINUTES = 5

def get_event_time(event):
    try:
        return datetime.strptime(
            event.get("timestamp", ""),
            "%Y-%m-%d %H:%M:%S"
        )
    except (ValueError, TypeError):
        return None

def get_ml_features(events, index):
    event = events[index]
    event_type = event.get("event_type", "unknown")
    event_time = get_event_time(event)

    if event_time is None:
        window_events = [event]
    else:
        window_start = event_time - timedelta(
            minutes=WINDOW_MINUTES
        )

        window_events = []

        for previous in events[:index + 1]:
            previous_time = get_event_time(previous)

            if previous_time is not None:
                if window_start <= previous_time <= event_time:
                    window_events.append(previous)

        if not window_events:
            window_events = [event]

    failed_login_count = sum(
        1 for item in window_events
        if item.get("event_type") == "failed_login"
    )

    unusual_resource_access = int(
        event_type in ["unusual_access", "unusual_resource_access"]
    )

    decoy_interaction = int(
        event_type == "decoy_access"
    )

    events_in_window = len(window_events)

    return (
        failed_login_count,
        unusual_resource_access,
        decoy_interaction,
        events_in_window
    )

def run_dicto():
    file_path = "logs/events.json"

    if not os.path.exists(file_path):
        print("No event log found")
        return

    with open(file_path, "r") as file:
        events = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    print("========== DICTO SYSTEM ==========")
    print("Total events:", len(events))

    for index, event in enumerate(events):
        event_type = event.get("event_type", "unknown")

        if event_type == "normal_access":
            rule_result = "NORMAL"
        elif event_type == "failed_login":
            rule_result = "SUSPICIOUS"
        elif event_type == "decoy_access":
            rule_result = "HIGH RISK"
        else:
            rule_result = "UNKNOWN"

        features = get_ml_features(events, index)

        ml_result = predict_event(*features)

        risk_score, risk_level = calculate_risk(event_type)

        if rule_result == "HIGH RISK":
            final_result = "HIGH RISK"
        elif rule_result == "SUSPICIOUS" or ml_result == "SUSPICIOUS":
            final_result = "SUSPICIOUS"
        else:
            final_result = rule_result

        print("\nEvent:", event_type)
        print("ML Features:", features)
        print("Rule Detection:", rule_result)
        print("ML Detection:", ml_result)
        print("Final Detection:", final_result)
        print("Risk Score:", risk_score)
        print("Risk Level:", risk_level)
        print("----------------------------------")

if __name__ == "__main__":
    run_dicto()
