"""
app.py
-------
AI Product Planning Tool — Streamlit Dashboard

Run with:
    cd streamlit
    streamlit run app.py
"""

import sys
import os

# Allow importing db_utils.py from the ../python folder
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "python"))

import streamlit as st
from db_utils import init_db, add_feature, get_all_features, delete_feature, get_stats

# ---------------------------------------------------------
# Page config
# ---------------------------------------------------------
st.set_page_config(
    page_title="AI Product Planning Tool",
    page_icon="📊",
    layout="wide",
)

# Make sure the database + table exist
init_db()

st.title("📊 AI Product Planning Tool")
st.write("A data-driven feature prioritization dashboard for Product Managers.")

# ---------------------------------------------------------
# Dashboard metrics
# ---------------------------------------------------------
stats = get_stats()

col1, col2, col3 = st.columns(3)
col1.metric("Total Features", stats["total"])
col2.metric("🔥 High Priority (≥70)", stats["high_priority"])
col3.metric("⭐ Average Priority", stats["avg_score"])

st.divider()

# ---------------------------------------------------------
# Add new feature form
# ---------------------------------------------------------
st.header("➕ Add New Feature")

with st.form("add_feature_form", clear_on_submit=True):
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Feature Name")
        customer_votes = st.number_input("Customer Votes", min_value=0, step=1)
    with c2:
        business_impact = st.select_slider(
            "Business Impact", options=list(range(1, 11)), value=5
        )
        engineering_effort = st.select_slider(
            "Engineering Effort", options=list(range(1, 11)), value=5
        )

    description = st.text_area("Description")
    submitted = st.form_submit_button("Calculate Priority & Add Feature")

    if submitted:
        if not name.strip():
            st.error("Feature name is required.")
        else:
            score = add_feature(
                name, description, int(customer_votes), business_impact, engineering_effort
            )
            st.success(f"Added '{name}' with priority score {score}!")
            st.rerun()

st.divider()

# ---------------------------------------------------------
# Feature list
# ---------------------------------------------------------
st.header("📋 Feature List")

features = get_all_features()

if not features:
    st.info("No features yet. Add your first feature above, or run seed_data.py for sample data.")
else:
    for f in features:
        stars = "⭐" * max(1, round(f["priority_score"] / 20))
        with st.container(border=True):
            c1, c2, c3 = st.columns([4, 1, 1])
            with c1:
                st.subheader(f"{f['name']}  —  {f['priority_score']} {stars}")
                if f["description"]:
                    st.caption(f["description"])
                st.write(
                    f"Votes: **{f['customer_votes']}**  |  "
                    f"Business Impact: **{f['business_impact']}/10**  |  "
                    f"Engineering Effort: **{f['engineering_effort']}/10**"
                )
            with c3:
                if st.button("🗑️ Delete", key=f"del_{f['id']}"):
                    delete_feature(f["id"])
                    st.rerun()

st.divider()

# ---------------------------------------------------------
# AI Recommendation
# ---------------------------------------------------------
st.header("🤖 AI Recommendation")

if features:
    top = features[0]  # already sorted by priority_score DESC
    reasons = []
    if top["customer_votes"] >= 40:
        reasons.append("High customer demand")
    if top["business_impact"] >= 7:
        reasons.append("High business value")
    if top["engineering_effort"] <= 4:
        reasons.append("Low engineering effort")
    if not reasons:
        reasons.append("Best overall balance of demand, impact, and effort")

    st.success(f"**Build '{top['name']}' first.**")
    st.write("**Reason:**")
    for r in reasons:
        st.write(f"- {r}")
else:
    st.info("Add features to get an AI recommendation.")
