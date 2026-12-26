
import streamlit as st
import pandas as pd
import json
import os
import plotly.express as px

from backend.device_profile import get_device_profile

st.set_page_config(
    page_title="DICTO Security Dashboard",
    page_icon="🛡️",
    layout="wide"
)


def load_json_lines(path):
    records = []

    if os.path.exists(path):
        with open(path, "r") as file:
            for line in file:
                if line.strip():
                    try:
                        records.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue

    return records


def load_json(path):
    if os.path.exists(path):
        try:
            with open(path, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    return []


# Load project data
events = load_json_lines("logs/events.json")
alerts = load_json("logs/alerts.json")
responses = load_json("logs/response_actions.json")
device = get_device_profile()


# Dashboard title
st.title("🛡️ DICTO Security Dashboard")
st.caption("Adaptive Virtual Device Deception System")

if st.button("Refresh Dashboard"):
    st.rerun()

st.divider()


# System overview
st.subheader("System Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", len(events))
col2.metric("Total Alerts", len(alerts))

col3.metric(
    "High Risk Alerts",
    sum(1 for a in alerts if a.get("risk_level") == "HIGH")
)

col4.metric(
    "Isolation Recommendations",
    sum(
        1 for r in responses
        if r.get("response_action") == "ISOLATION_RECOMMENDED"
    )
)

st.divider()


# Device information
st.subheader("Device Information")

device_data = {
    "Device Name": device["device_name"],
    "Operating System": device["operating_system"],
    "OS Version": device["os_version"],
    "Architecture": device["architecture"],
    "Processor": device["processor"]
}

device_df = pd.DataFrame(
    list(device_data.items()),
    columns=["Property", "Value"]
)

st.dataframe(
    device_df,
    width="stretch",
    hide_index=True
)

st.divider()


# Security events
st.subheader("Security Events")

if events:
    event_df = pd.DataFrame(events)

    event_types = ["All Events"] + sorted(
        event_df["event_type"].dropna().unique().tolist()
    )

    selected_event = st.selectbox(
        "Filter Events",
        event_types
    )

    if selected_event != "All Events":
        filtered_events = event_df[
            event_df["event_type"] == selected_event
        ]
    else:
        filtered_events = event_df

    st.write("Event Records:", len(filtered_events))

    event_counts = (
        event_df["event_type"]
        .value_counts()
        .reset_index()
    )

    event_counts.columns = ["Event Type", "Count"]

    fig_events = px.bar(
        event_counts,
        x="Event Type",
        y="Count",
        title="Event Distribution"
    )

    st.plotly_chart(fig_events, width="stretch")

    st.dataframe(
        filtered_events,
        width="stretch",
        hide_index=True
    )

else:
    st.info("No security events recorded.")


st.divider()


# Security alerts
st.subheader("Security Alerts")

if alerts:
    alert_df = pd.DataFrame(alerts)

    st.dataframe(
        alert_df,
        width="stretch",
        hide_index=True
    )
else:
    st.info("No security alerts found.")


st.divider()


# Risk analysis
st.subheader("Risk Analysis")

if alerts:
    risk_df = pd.DataFrame(alerts)

    risk_counts = (
        risk_df["risk_level"]
        .value_counts()
        .reset_index()
    )

    risk_counts.columns = ["Risk Level", "Count"]

    fig_risk = px.pie(
        risk_counts,
        names="Risk Level",
        values="Count",
        title="Risk Level Distribution"
    )

    st.plotly_chart(fig_risk, width="stretch")

else:
    st.info("Risk data is not available.")


st.divider()


# Response management
st.subheader("Response Management")

if responses:
    response_df = pd.DataFrame(responses)

    st.dataframe(
        response_df,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "All response actions are simulated recommendations. "
        "No actual device isolation is performed."
    )

else:
    st.info("No response records available.")


st.divider()

st.caption(
    "DICTO | Local Simulated Security Monitoring System"
)


st.divider()

# Performance Evaluation
st.subheader("Machine Learning Performance Evaluation")

evaluation_path = "data/evaluation_report.json"

if os.path.exists(evaluation_path):

    with open(evaluation_path, "r") as file:
        evaluation = json.load(file)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Accuracy",
        str(evaluation["accuracy"]) + "%"
    )

    col2.metric(
        "Precision",
        str(evaluation["precision"]) + "%"
    )

    col3.metric(
        "Recall",
        str(evaluation["recall"]) + "%"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "F1 Score",
        str(evaluation["f1_score"]) + "%"
    )

    col5.metric(
        "False Positive Rate",
        str(evaluation["false_positive_rate"]) + "%"
    )

    col6.metric(
        "Detection Latency",
        str(evaluation["average_prediction_latency_ms"]) + " ms"
    )

    st.subheader("Confusion Matrix Results")

    matrix_data = pd.DataFrame({
        "Measurement": [
            "True Positives",
            "True Negatives",
            "False Positives",
            "False Negatives"
        ],
        "Count": [
            evaluation["true_positives"],
            evaluation["true_negatives"],
            evaluation["false_positives"],
            evaluation["false_negatives"]
        ]
    })

    st.dataframe(
        matrix_data,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "These results are based on the synthetic training dataset "
        "and are not verified real-world security performance."
    )

else:
    st.warning(
        "Evaluation report not found. "
        "Run python models\\evaluation.py first."
    )
