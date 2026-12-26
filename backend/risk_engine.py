
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Create input variables
failed_logins = ctrl.Antecedent(
    np.arange(0, 6, 1), "failed_logins"
)

unusual_access = ctrl.Antecedent(
    np.arange(0, 2, 1), "unusual_access"
)

decoy_access = ctrl.Antecedent(
    np.arange(0, 2, 1), "decoy_access"
)

# Create output variable
risk = ctrl.Consequent(
    np.arange(0, 101, 1), "risk"
)

# Define membership functions
failed_logins["low"] = fuzz.trimf(
    failed_logins.universe, [0, 0, 1]
)

failed_logins["medium"] = fuzz.trimf(
    failed_logins.universe, [0, 2, 4]
)

failed_logins["high"] = fuzz.trimf(
    failed_logins.universe, [3, 5, 5]
)

unusual_access["low"] = fuzz.trimf(
    unusual_access.universe, [0, 0, 1]
)

unusual_access["high"] = fuzz.trimf(
    unusual_access.universe, [0, 1, 1]
)

decoy_access["low"] = fuzz.trimf(
    decoy_access.universe, [0, 0, 1]
)

decoy_access["high"] = fuzz.trimf(
    decoy_access.universe, [0, 1, 1]
)

risk["low"] = fuzz.trimf(
    risk.universe, [0, 0, 40]
)

risk["medium"] = fuzz.trimf(
    risk.universe, [25, 50, 75]
)

risk["high"] = fuzz.trimf(
    risk.universe, [60, 100, 100]
)

# Define fuzzy rules
rule1 = ctrl.Rule(
    failed_logins["low"] &
    unusual_access["low"] &
    decoy_access["low"],
    risk["low"]
)

rule2 = ctrl.Rule(
    failed_logins["medium"] |
    unusual_access["high"],
    risk["medium"]
)

rule3 = ctrl.Rule(
    failed_logins["high"] |
    decoy_access["high"],
    risk["high"]
)

# Create fuzzy control system
risk_system = ctrl.ControlSystem([
    rule1, rule2, rule3
])


def calculate_risk(event_type):

    failed = 0
    unusual = 0
    decoy = 0

    if event_type == "failed_login":
        failed = 1

    elif event_type == "decoy_access":
        decoy = 1

    elif event_type != "normal_access":
        failed = 2

    simulation = ctrl.ControlSystemSimulation(
        risk_system
    )

    simulation.input["failed_logins"] = failed
    simulation.input["unusual_access"] = unusual
    simulation.input["decoy_access"] = decoy

    simulation.compute()

    score = round(simulation.output["risk"])

    if score < 35:
        level = "LOW"

    elif score < 70:
        level = "MEDIUM"

    else:
        level = "HIGH"

    return score, level


if __name__ == "__main__":

    print("DICTO FUZZY LOGIC RISK ENGINE")
    print("--------------------------------")

    test_events = [
        "normal_access",
        "failed_login",
        "decoy_access"
    ]

    for event in test_events:

        score, level = calculate_risk(event)

        print("Event:", event)
        print("Risk Score:", score)
        print("Risk Level:", level)
        print("--------------------------------")
