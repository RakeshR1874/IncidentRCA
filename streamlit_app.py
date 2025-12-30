import streamlit as st
import requests
import pandas as pd

# -------------------------------------------------
# Page Config & Theme
# -------------------------------------------------
st.set_page_config(page_title="Incident Root Cause Analysis", layout="wide")

st.markdown(
    """
    <style>
    body {
        background-color: #020617;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Incident Root Cause Analysis Dashboard")

# -------------------------------------------------
# Helper Functions
# -------------------------------------------------
def recommend_actions(node_type, node_name):
    if node_type == "service":
        return [
            f"Check latency and error rate for {node_name}",
            f"Review recent deployments for {node_name}",
            f"Inspect service logs for anomalies",
        ]
    if node_type == "pod":
        return [
            f"Check pod restarts for {node_name}",
            f"Inspect CPU and memory limits",
        ]
    if node_type == "host":
        return [
            f"Inspect host resource utilization",
            f"Check network connectivity",
        ]
    return ["Perform manual investigation"]

# -------------------------------------------------
# Input Section
# -------------------------------------------------
case_id = st.selectbox(
    "Select Incident Case ID",
    options=["1", "2", "3"]
)

if st.button("Analyze Incident"):
    with st.spinner("Analyzing incident..."):
        response = requests.post(
            "http://127.0.0.1:8000/analyze",
            json={"case_id": case_id}
        )

    data = response.json()
    root_causes = data["root_causes"]

    # -------------------------------------------------
    # Incident Summary (Premium, No Raw Dicts)
    # -------------------------------------------------
    st.markdown("## Incident Summary")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Incident ID", case_id)
    c2.metric("Severity", "High")
    c3.metric("Status", "Investigating")
    c4.metric("Affected Services", "3")

    st.caption("Affected services: frontend, checkoutservice, productcatalogservice")

    # -------------------------------------------------
    # Data Preparation
    # -------------------------------------------------
    df = pd.DataFrame(root_causes)

    # Overall system confidence
    overall_conf = round(df["confidence_pct"].mean(), 2)
    st.metric("Overall Analysis Confidence", f"{overall_conf}%")

    st.success("Analysis complete")

    # -------------------------------------------------
    # Most Likely Root Cause
    # -------------------------------------------------
    top = df.iloc[0]

    if top["confidence_pct"] >= 80:
        st.success("High-confidence root cause detected")
    elif top["confidence_pct"] >= 40:
        st.warning("Moderate-confidence result — verify manually")
    else:
        st.error("Low-confidence analysis — manual investigation recommended")

    st.markdown("## Most Likely Root Cause")

    c1, c2, c3 = st.columns(3)
    c1.metric("Component", top["node"])
    c2.metric("Type", top["type"].capitalize())
    c3.metric("Confidence (%)", top["confidence_pct"])

    st.info(top["explanation"])

    # -------------------------------------------------
    # Recommended Actions (Runbook Style)
    # -------------------------------------------------
    st.markdown("## Recommended Actions")

    for action in recommend_actions(top["type"], top["node"]):
        st.markdown(
            f"""
            <div style="
                padding:10px;
                margin-bottom:8px;
                border-left:4px solid #4CAF50;
                background-color:#0f172a;
                border-radius:6px;
            ">
            {action}
            </div>
            """,
            unsafe_allow_html=True
        )

    # -------------------------------------------------
    # Incident Timeline (Conceptual but Premium)
    # -------------------------------------------------
    st.markdown("## Incident Timeline")

    st.write("""
    - T0: Anomaly detected in frontend latency  
    - T1: Correlated metric deviations observed  
    - T2: Dependency graph constructed  
    - T3: Root cause ranking completed  
    """)

    # -------------------------------------------------
    # Ranked Root Causes Table
    # -------------------------------------------------
    st.markdown("## Ranked Root Causes")

    st.dataframe(
        df[["node", "type", "confidence_pct"]]
        .rename(columns={
            "node": "Component",
            "type": "Type",
            "confidence_pct": "Confidence (%)"
        })
        .sort_values("Confidence (%)", ascending=False),
        width="stretch"
    )

    # -------------------------------------------------
    # Confidence Chart
    # -------------------------------------------------
    st.markdown("## Confidence Comparison")

    st.bar_chart(
        df.set_index("node")["confidence_pct"],
        height=300
    )

    st.caption(
        "Confidence reflects relative impact contribution, not absolute fault probability."
    )

    # -------------------------------------------------
    # Export Report
    # -------------------------------------------------
    st.download_button(
        label="Export RCA Report (JSON)",
        data=df.to_json(orient="records"),
        file_name=f"incident_{case_id}_rca.json",
        mime="application/json"
    )

    # -------------------------------------------------
    # Explainability
    # -------------------------------------------------
    with st.expander("How this analysis works"):
        st.write("""
        - Builds a dependency graph from system metrics  
        - Filters noisy signals using correlation analysis  
        - Ranks components using regression-based influence modeling  
        - Normalizes raw scores into confidence percentages  
        - Produces explainable, ranked root causes  
        """)

    st.caption(
        "This system currently analyzes historical incident datasets for offline RCA simulation."
    )
