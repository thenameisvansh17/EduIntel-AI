from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import hero
from components.ui import metric_card
from components.ui import section
from components.ui import footer

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================================
# Load CSS
# ==========================================================

css_file = (
    Path(__file__).resolve().parents[1]
    / "assets"
    / "style.css"
)

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True,
    )

# ==========================================================
# Load Dataset
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset_generator"
    / "output"
    / "master_dataset.csv"
)

df = pd.read_csv(DATA_PATH)

# ==========================================================
# Hero
# ==========================================================

hero()

section("📊 Dashboard Overview")

# ==========================================================
# KPI Cards
# ==========================================================

c1, c2, c3, c4 = st.columns(4)

with c1:
    metric_card(
        "Students",
        len(df),
        "👨‍🎓"
    )

with c2:
    metric_card(
        "Average %",
        f"{df['percentage'].mean():.2f}%",
        "📈"
    )

with c3:
    metric_card(
        "Attendance",
        f"{df['attendance_percentage'].mean():.2f}%",
        "✅"
    )

with c4:
    metric_card(
        "Pass Rate",
        f"{(df['result'].eq('Pass').mean()*100):.2f}%",
        "🏆"
    )

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Dashboard Charts
# ==========================================================

section("📊 Dashboard Analytics")

col1, col2 = st.columns(2)
# ==========================================================
# Grade Distribution
# ==========================================================

with col1:

    grade_counts = (
        df["grade"]
        .value_counts()
        .reset_index()
    )

    grade_counts.columns = [
        "Grade",
        "Students"
    ]

    fig_grade = px.pie(
        grade_counts,
        names="Grade",
        values="Students",
        hole=0.55,
        title="🎓 Grade Distribution",
        color_discrete_sequence=px.colors.qualitative.Bold,
    )

    fig_grade.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white",
        height=450,
        title_x=0.30,
        margin=dict(l=20, r=20, t=60, b=20),
        font=dict(size=15)
    )

    st.plotly_chart(
        fig_grade,
        use_container_width=True
    )

# ==========================================================
# Gender Distribution
# ==========================================================

with col2:

    gender_counts = (
        df["gender"]
        .value_counts()
        .reset_index()
    )

    gender_counts.columns = [
        "Gender",
        "Students"
    ]

    fig_gender = px.bar(
        gender_counts,
        x="Gender",
        y="Students",
        text="Students",
        color="Gender",
        title="👨‍🎓 Gender Distribution",
        color_discrete_sequence=px.colors.qualitative.Set2,
    )

    fig_gender.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white",
        showlegend=False,
        title_x=0.25,
        height=450,
        xaxis_title="Gender",
        yaxis_title="Students"
    )

    st.plotly_chart(
        fig_gender,
        use_container_width=True
    )

# ==========================================================
# Attendance Analytics
# ==========================================================

section("📈 Attendance Analytics")

fig_attendance = px.histogram(
    df,
    x="attendance_percentage",
    nbins=20,
    title="Attendance Distribution",
    color_discrete_sequence=["#2563EB"],
)

fig_attendance.update_layout(
    paper_bgcolor="white",
    plot_bgcolor="white",
    title_x=0.25,
    height=450,
    xaxis_title="Attendance Percentage",
    yaxis_title="Number of Students"
)

st.plotly_chart(
    fig_attendance,
    use_container_width=True
)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Student Tables
# ==========================================================

section("👨‍🎓 Student Performance")

col1, col2 = st.columns(2)
# ==========================================================
# Top Performers
# ==========================================================

with col1:

    section("🏆 Top Performers")

    top_students = (
        df.sort_values(
            by="percentage",
            ascending=False
        )[
            [
                "student_id",
                "first_name",
                "last_name",
                "class",
                "section",
                "percentage",
                "grade",
            ]
        ]
        .head(10)
    )

    st.dataframe(
        top_students,
        use_container_width=True,
        hide_index=True,
    )

# ==========================================================
# At-Risk Students
# ==========================================================

with col2:

    section("⚠️ At-Risk Students")

    risk_students = (
        df[
            (
                (df["percentage"] < df["percentage"].quantile(0.25))
                |
                (
                    df["attendance_percentage"]
                    < df["attendance_percentage"].quantile(0.25)
                )
            )
        ][
            [
                "student_id",
                "first_name",
                "last_name",
                "attendance_percentage",
                "percentage",
                "grade",
            ]
        ]
        .head(10)
    )

    st.dataframe(
        risk_students,
        use_container_width=True,
        hide_index=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Student Search
# ==========================================================

section("🔍 Student Search")

student_id = st.text_input(
    "Enter Student ID",
    placeholder="Example: STU000001"
)

if student_id:

    result = df[
        df["student_id"].str.upper()
        ==
        student_id.upper()
    ]

    if result.empty:

        st.error("❌ Student not found.")

    else:

        st.success("✅ Student Found")

        st.dataframe(
            result,
            use_container_width=True,
            hide_index=True,
        )

st.markdown("<br>", unsafe_allow_html=True)