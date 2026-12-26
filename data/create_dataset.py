
import csv
import random
import os

random.seed(42)

os.makedirs("data", exist_ok=True)

with open("data/training_data.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "failed_login_count",
        "unusual_resource_access",
        "decoy_interaction",
        "events_in_window",
        "is_suspicious"
    ])

    for i in range(500):
        failed_login_count = random.randint(0, 5)
        unusual_resource_access = random.randint(0, 1)
        decoy_interaction = random.randint(0, 1)
        events_in_window = random.randint(1, 20)

        if (failed_login_count >= 3 or
            unusual_resource_access == 1 or
            decoy_interaction == 1):
            is_suspicious = 1
        else:
            is_suspicious = 0

        writer.writerow([
            failed_login_count,
            unusual_resource_access,
            decoy_interaction,
            events_in_window,
            is_suspicious
        ])

print("DICTO training dataset created successfully")
print("Total records: 500")
