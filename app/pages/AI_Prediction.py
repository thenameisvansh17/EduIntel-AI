import joblib
import pandas as pd
import streamlit as st
from pathlib import Path

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="AI Prediction",
    page_icon="🤖",
    layout="wide"
)

# ==========================================================
# Load Model
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = PROJECT_ROOT / "models" / "performance_model.pkl"

model = joblib.load(MODEL_PATH)

# ==========================================================
# Title
# ==========================================================

st.title("🤖 Student Performance Prediction")

# ==========================================================
# User Inputs
# ==========================================================

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

age = st.slider(
    "Age",
    5,
    20,
    15
)

student_class = st.selectbox(
    "Class",
    [str(i) for i in range(1, 13)]
)

attendance = st.slider(
    "Attendance %",
    50,
    100,
    85
)

payment_status = st.selectbox(
    "Fee Status",
    ["Paid", "Pending", "Partial"]
)

grade = st.selectbox(
    "Current Grade",
    ["A", "B", "C", "D", "F"]
)

result = st.selectbox(
    "Current Result",
    ["Pass", "Fail"]
)

# ==========================================================
# Prediction
# ==========================================================

if st.button("Predict Performance"):

    gender_value = 1 if gender == "Male" else 0

    class_value = int(student_class) - 1

    payment_map = {
        "Paid": 2,
        "Pending": 1,
        "Partial": 0,
    }

    grade_map = {
        "A": 0,
        "B": 1,
        "C": 2,
        "D": 3,
        "F": 4,
    }

    result_map = {
        "Pass": 1,
        "Fail": 0,
    }

    input_df = pd.DataFrame(
        [[
            gender_value,
            age,
            class_value,
            attendance,
            payment_map[payment_status],
            grade_map[grade],
            result_map[result],
        ]],
        columns=[
            "gender",
            "age",
            "class",
            "attendance_percentage",
            "payment_status",
            "grade",
            "result",
        ],
    )

    prediction = model.predict(input_df)[0]

    # ======================================================
    # Performance Level
    # ======================================================

    if prediction >= 90:
        predicted_grade = "A+"
        performance = "Excellent"
        color = "success"

    elif prediction >= 80:
        predicted_grade = "A"
        performance = "Very Good"
        color = "success"

    elif prediction >= 70:
        predicted_grade = "B"
        performance = "Good"
        color = "info"

    elif prediction >= 60:
        predicted_grade = "C"
        performance = "Average"
        color = "warning"

    else:
        predicted_grade = "D"
        performance = "Needs Improvement"
        color = "error"

    # ======================================================
    # Display Results
    # ======================================================

    st.metric(
        "Predicted Percentage",
        f"{prediction:.2f}%"
    )

    st.write("### 🎓 Predicted Grade")
    st.info(predicted_grade)

    st.write("### 📈 Performance Level")

    if color == "success":
        st.success(performance)

    elif color == "info":
        st.info(performance)

    elif color == "warning":
        st.warning(performance)

    else:
        st.error(performance)

    # ======================================================
    # AI Recommendations
    # ======================================================

    st.write("### 💡 AI Recommendations")

    recommendations = []

    if attendance < 75:
        recommendations.append(
            "📌 Improve your attendance above 75%."
        )

    if payment_status != "Paid":
        recommendations.append(
            "💰 Clear pending school fees on time."
        )

    if prediction >= 90:
        recommendations.append(
            "🏆 Excellent performance! Keep maintaining your current study routine."
        )

    elif prediction >= 80:
        recommendations.append(
            "📚 Very good performance. A little more revision can help you score above 90%."
        )

    elif prediction >= 70:
        recommendations.append(
            "📝 Practice weak subjects and solve previous year papers regularly."
        )

    elif prediction >= 60:
        recommendations.append(
            "⏰ Create a daily study schedule and improve your attendance."
        )

    else:
        recommendations.append(
            "🚨 Meet your teacher, identify weak subjects, and follow a structured study plan."
        )

    for recommendation in recommendations:
        st.write(recommendation)