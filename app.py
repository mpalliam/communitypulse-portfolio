"""Interactive CommunityPulse portfolio walkthrough with fictional aggregates."""

import pandas as pd
import streamlit as st

MONTHS = ["2023-01", "2023-02", "2023-03", "2023-04"]
ACTIVITY = pd.DataFrame(
    {"Posts": [120, 135, 126, 151], "Comments": [420, 490, 475, 530]},
    index=pd.Index(MONTHS, name="Month"),
)
MODELS = pd.DataFrame(
    {
        "Individual activity": [0.44, 0.47],
        "Reply network": [0.35, 0.37],
        "Combined": [0.45, 0.47],
    },
    index=pd.Index(["Early", "Late"], name="Snapshot"),
)
TOPICS = pd.DataFrame(
    {
        "Questions": [80, 60, 45],
        "Unanswered": [16, 9, 12],
        "Contributors": [42, 32, 27],
    },
    index=pd.Index(["Python", "Web development", "Debugging"], name="Topic"),
)

st.set_page_config(page_title="CommunityPulse", page_icon="📊", layout="wide")
st.title("CommunityPulse")
st.caption("Portfolio demo • All counts, scores, and topic examples are synthetic.")
with st.sidebar:
    start, end = st.select_slider("Activity months", options=MONTHS, value=(MONTHS[0], MONTHS[-1]))
    snapshot = st.selectbox("Model snapshot", MODELS.index)
    topic = st.selectbox("Topic", TOPICS.index)

activity = ACTIVITY.loc[start:end]
overview, activity_tab, models, topics = st.tabs(
    ["Overview", "Data and activity", "Model results", "Topics"]
)

with overview:
    st.write("Explore activity, compare inactivity models, and review topic participation.")
    posts, comments = st.columns(2)
    posts.metric("Posts in selected period", f"{activity['Posts'].sum():,}")
    comments.metric("Comments in selected period", f"{activity['Comments'].sum():,}")

with activity_tab:
    st.line_chart(activity, y_label="Count")
    st.dataframe(activity)

with models:
    st.write(f"Illustrative average precision for the {snapshot.lower()} snapshot.")
    st.bar_chart(MODELS.loc[snapshot].rename("Average precision"), y_label="Average precision")
    st.dataframe(MODELS.style.format("{:.2f}"))

with topics:
    row = TOPICS.loc[topic]
    questions, unanswered, contributors = st.columns(3)
    questions.metric("Questions", int(row["Questions"]))
    unanswered.metric("Unanswered rate", f"{row['Unanswered'] / row['Questions']:.0%}")
    contributors.metric("Contributors", int(row["Contributors"]))
    st.dataframe(TOPICS)
