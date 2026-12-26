
import pandas as pd
import joblib
import json
import os
import time

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

data = pd.read_csv("data/training_data.csv")

X = data.drop("is_suspicious", axis=1)
y = data["is_suspicious"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = joblib.load("models/dicto_random_forest.joblib")

# Measure prediction time
start_time = time.perf_counter()

predictions = model.predict(X_test)

end_time = time.perf_counter()

total_time = end_time - start_time
average_latency = (total_time / len(X_test)) * 1000

# Calculate evaluation metrics
accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, zero_division=0)
recall = recall_score(y_test, predictions, zero_division=0)
f1 = f1_score(y_test, predictions, zero_division=0)

tn, fp, fn, tp = confusion_matrix(
    y_test,
    predictions,
    labels=[0, 1]
).ravel()

false_positive_rate = (
    fp / (fp + tn) if (fp + tn) > 0 else 0
)

results = {
    "test_records": len(X_test),
    "accuracy": round(accuracy * 100, 2),
    "precision": round(precision * 100, 2),
    "recall": round(recall * 100, 2),
    "f1_score": round(f1 * 100, 2),
    "false_positive_rate": round(false_positive_rate * 100, 2),
    "average_prediction_latency_ms": round(average_latency, 4),
    "true_positives": int(tp),
    "true_negatives": int(tn),
    "false_positives": int(fp),
    "false_negatives": int(fn)
}

print("DICTO PERFORMANCE EVALUATION")
print("----------------------------")

for key, value in results.items():
    print(key, ":", value)

os.makedirs("data", exist_ok=True)

with open("data/evaluation_report.json", "w") as file:
    json.dump(results, file, indent=4)

print("----------------------------")
print("Evaluation report saved successfully!")
