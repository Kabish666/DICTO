
import pandas as pd
import joblib
import os

FEATURES = [
    "failed_login_count",
    "unusual_resource_access",
    "decoy_interaction",
    "events_in_window"
]

def predict_event(failed_login_count, unusual_resource_access,
                  decoy_interaction, events_in_window):

    model_path = "models/dicto_random_forest.joblib"

    if not os.path.exists(model_path):
        raise FileNotFoundError("Trained model not found")

    model = joblib.load(model_path)

    data = pd.DataFrame([[
        failed_login_count,
        unusual_resource_access,
        decoy_interaction,
        events_in_window
    ]], columns=FEATURES)

    prediction = model.predict(data)[0]

    if prediction == 1:
        return "SUSPICIOUS"

    return "NORMAL"


if __name__ == "__main__":

    print("DICTO MACHINE LEARNING DETECTOR")
    print("--------------------------------")

    test_events = [
        ("Normal access", 0, 0, 0, 1),
        ("Repeated failed logins", 4, 0, 0, 6),
        ("Decoy interaction", 0, 0, 1, 1)
    ]

    for name, failed, unusual, decoy, count in test_events:

        result = predict_event(
            failed, unusual, decoy, count
        )

        print("Event:", name)
        print("ML Result:", result)
        print("--------------------------------")
