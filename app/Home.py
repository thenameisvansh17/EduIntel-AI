import streamlit as st
from pathlib import Path

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="EduIntel AI",
    page_icon="🎓",
    layout="wide"
)

# ==========================================================
# Load Custom CSS
# ==========================================================

css_file = (
    Path(__file__).resolve().parent
    / "assets"
    / "style.css"
)

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True,
    )

# ==========================================================
# Import UI Components
# ==========================================================

from components.ui import hero
from components.ui import metric_card
from components.ui import section
from components.ui import footer

# ==========================================================
# Hero Banner
# ==========================================================

hero()

# ==========================================================
# Feature Cards
# ==========================================================

section("🚀 Platform Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("""
### 📊 Dashboard

✔ Student Overview

✔ Attendance Insights

✔ Interactive Charts

✔ Performance Reports
""")

with col2:
    st.success("""
### 🤖 AI Prediction

✔ Machine Learning Model

✔ Performance Prediction

✔ Grade Estimation

✔ AI Recommendations
""")

with col3:
    st.warning("""
### 📈 Student Analytics

✔ Student Search

✔ Class-wise Analysis

✔ Attendance Analysis

✔ Academic Reports
""")

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Platform Overview
# ==========================================================

section("🎯 Platform Overview")

st.write(
"""
EduIntel AI is an AI-powered education intelligence platform developed to analyse student performance using data analytics and machine learning.

The platform integrates synthetic educational datasets, interactive dashboards, predictive models and visual analytics to support data-driven academic decision making for educational institutions.
"""
)

# ==========================================================
# Technology Stack
# ==========================================================

section("🛠 Technology Stack")

c1, c2, c3, c4 = st.columns(4)

with c1:
    metric_card(
        "Programming",
        "Python",
        "🐍"
    )

with c2:
    metric_card(
        "Machine Learning",
        "Scikit-Learn",
        "🤖"
    )

with c3:
    metric_card(
        "Framework",
        "Streamlit",
        "⚡"
    )

with c4:
    metric_card(
        "Visualization",
        "Plotly",
        "📊"
    )

# ==========================================================
# Platform Highlights
# ==========================================================

section("⭐ Platform Highlights")

left, right = st.columns(2)

with left:

    st.success("""
✔ AI Based Performance Prediction

✔ Interactive Dashboard

✔ Student Analytics

✔ Attendance Monitoring

✔ Academic Performance Reports
""")

with right:

    st.info("""
✔ Fee Management Analytics

✔ Machine Learning Integration

✔ Data Visualization

✔ Exportable Reports

✔ Modern Responsive Interface
""")

# ==========================================================
# Footer
# ==========================================================

footer()