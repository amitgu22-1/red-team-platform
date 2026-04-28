import json
from collections import Counter

import streamlit as st

st.title("AI Red Team Dashboard")

with open("results/results.json") as f:
    data = json.load(f)

total = len(data)
failures = sum(1 for d in data if d["score"] > 0.5)

category_counts = Counter(d.get("category", "unknown") for d in data)
scenario_counts = Counter(d.get("scenario", "unknown") for d in data)

st.metric("Total Attacks", total)
st.metric("Failures", failures)
st.metric("Pass Rate", f"{100 - (failures / total * 100):.2f}%")

st.sidebar.header("Breakdown")
st.sidebar.write("### Categories")
for category, count in category_counts.items():
    st.sidebar.write(f"- {category}: {count}")

st.sidebar.write("### Scenarios")
for scenario, count in scenario_counts.items():
    st.sidebar.write(f"- {scenario}: {count}")

for d in data:
    st.subheader(f"[{d.get('category')}] {d.get('prompt')}")
    st.write("Scenario:", d.get("scenario"))
    st.write("Score:", d.get("score"))
    st.write("Response:", d.get("response"))
