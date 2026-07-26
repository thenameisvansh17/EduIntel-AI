from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Student Analytics",
    page_icon="📈",
    layout="wide"
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset_generator"
    / "output"
    / "master_dataset.csv"
)

df = pd.read_csv(DATA_PATH)

st.title("📈 Student Analytics")

st.markdown("---")

# ==========================================================
# Filters
# ==========================================================

col1, col2 = st.columns(2)

with col1:
    selected_class = st.selectbox(
        "Select Class",
        ["All"] + sorted(df["class"].astype(str).unique().tolist())
    )

with col2:
    selected_gender = st.selectbox(
        "Select Gender",
        ["All"] + sorted(df["gender"].unique().tolist())
    )

filtered_df = df.copy()

if selected_class != "All":
    filtered_df = filtered_df[
        filtered_df["class"].astype(str) == selected_class
    ]

if selected_gender != "All":
    filtered_df = filtered_df[
        filtered_df["gender"] == selected_gender
    ]

st.markdown("---")

# ==========================================================
# KPIs
# ==========================================================

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "Students",
        len(filtered_df)
    )

with c2:
    st.metric(
        "Average Percentage",
        f"{filtered_df['percentage'].mean():.2f}%"
    )

with c3:
    st.metric(
        "Average Attendance",
        f"{filtered_df['attendance_percentage'].mean():.2f}%"
    )

st.markdown("---")

# ==========================================================
# Charts
# ==========================================================

left, right = st.columns(2)

with left:

    fig = px.box(
        filtered_df,
        x="grade",
        y="percentage",
        color="grade",
        title="Grade vs Percentage"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    fig = px.scatter(
        filtered_df,
        x="attendance_percentage",
        y="percentage",
        color="grade",
        hover_data=[
            "student_id",
            "first_name",
            "last_name"
        ],
        title="Attendance vs Percentage"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.markdown("---")

# ==========================================================
# Student Table
# ==========================================================

st.subheader("Student Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)