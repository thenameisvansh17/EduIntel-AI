"""Marks generator module."""
"""
=========================================================
EduIntel AI
Marks Dataset Generator

Phase 5
=========================================================
"""

import random

import pandas as pd

from dataset_generator.config import RANDOM_SEED

random.seed(RANDOM_SEED)


# ==========================================================
# Subjects
# ==========================================================

SUBJECTS = [
    "english",
    "hindi",
    "mathematics",
    "science",
    "social_science",
    "computer",
]


# ==========================================================
# Marks Generator
# ==========================================================

def generate_subject_marks(attendance_percentage: float) -> dict:
    """
    Generate subject-wise marks based on attendance.
    """

    if attendance_percentage >= 90:
        low, high = 75, 100

    elif attendance_percentage >= 75:
        low, high = 60, 90

    elif attendance_percentage >= 60:
        low, high = 45, 75

    else:
        low, high = 25, 60

    marks = {}

    for subject in SUBJECTS:
        marks[subject] = random.randint(low, high)

    return marks

# ==========================================================
# Grade & Result
# ==========================================================

def calculate_grade(percentage: float) -> str:
    """
    Calculate grade from percentage.
    """

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 35:
        return "E"
    else:
        return "F"


def calculate_result(percentage: float) -> str:
    """
    Calculate Pass / Fail.
    """

    if percentage >= 35:
        return "Pass"

    return "Fail"


# ==========================================================
# Marks Dataset Generator
# ==========================================================

def generate_marks_dataset() -> pd.DataFrame:
    """
    Generate marks dataset using students and attendance.
    """

    from dataset_generator.config import OUTPUT_DIR

    students_df = pd.read_csv(
        OUTPUT_DIR / "students.csv"
    )

    attendance_df = pd.read_csv(
        OUTPUT_DIR / "attendance.csv"
    )

    merged_df = students_df.merge(
        attendance_df,
        on="student_id"
    )

    marks_records = []

    for _, row in merged_df.iterrows():

        subject_marks = generate_subject_marks(
            row["attendance_percentage"]
        )

        total = sum(subject_marks.values())

        percentage = round(
            total / len(SUBJECTS),
            2
        )

        marks_records.append({

            "student_id": row["student_id"],

            **subject_marks,

            "total": total,

            "percentage": percentage,

            "grade": calculate_grade(
                percentage
            ),

            "result": calculate_result(
                percentage
            )

        })

    return pd.DataFrame(marks_records)

# ==========================================================
# Save Dataset
# ==========================================================

def save_marks(df: pd.DataFrame):
    """
    Save marks dataset to CSV.
    """

    from dataset_generator.config import OUTPUT_DIR

    output_file = OUTPUT_DIR / "marks.csv"

    df.to_csv(output_file, index=False)

    print("\nGenerating marks completed...\n")

    print("=" * 60)
    print("Marks Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Records : {len(df)}")
    print("=" * 60)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("\nGenerating Marks Dataset...\n")

    marks_df = generate_marks_dataset()

    save_marks(marks_df)
    