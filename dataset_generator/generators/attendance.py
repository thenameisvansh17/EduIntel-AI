"""Attendance generator module."""
"""
=========================================================
EduIntel AI
Attendance Dataset Generator

Phase 4
=========================================================
"""

import random

import pandas as pd

from dataset_generator.config import (
    RANDOM_SEED,
    ATTENDANCE_STATUS,
    WORKING_DAYS,
)

random.seed(RANDOM_SEED)


# ==========================================================
# Attendance Generator
# ==========================================================

def generate_attendance(student_id: str) -> dict:
    """
    Generate attendance for one student.
    """

    present = random.randint(170, WORKING_DAYS)

    remaining = WORKING_DAYS - present

    absent = random.randint(0, remaining)

    remaining -= absent

    leave = random.randint(0, remaining)

    late = remaining - leave

    attendance_percentage = round(
        (present / WORKING_DAYS) * 100,
        2
    )

    if attendance_percentage >= 90:
        remark = "Excellent"

    elif attendance_percentage >= 75:
        remark = "Good"

    elif attendance_percentage >= 60:
        remark = "Average"

    else:
        remark = "Poor"

    attendance = {

        "student_id": student_id,

        "working_days": WORKING_DAYS,

        "present_days": present,

        "absent_days": absent,

        "leave_days": leave,

        "late_days": late,

        "attendance_percentage": attendance_percentage,

        "remark": remark,
    }

    return attendance
# ==========================================================
# Multiple Attendance Generator
# ==========================================================

def generate_attendance_dataset() -> pd.DataFrame:
    """
    Generate attendance dataset for all students.
    """

    from dataset_generator.config import OUTPUT_DIR

    # Read students dataset
    students_file = OUTPUT_DIR / "students.csv"

    students_df = pd.read_csv(students_file)

    attendance_records = []

    for _, row in students_df.iterrows():

        attendance_records.append(
            generate_attendance(
                row["student_id"]
            )
        )

    return pd.DataFrame(attendance_records)

# ==========================================================
# Save Dataset
# ==========================================================

def save_attendance(df: pd.DataFrame):
    """
    Save attendance dataset to CSV.
    """

    from dataset_generator.config import OUTPUT_DIR

    output_file = OUTPUT_DIR / "attendance.csv"

    df.to_csv(output_file, index=False)

    print("\nGenerating attendance completed...\n")

    print("=" * 60)
    print("Attendance Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Records : {len(df)}")
    print("=" * 60)

# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("\nGenerating Attendance Dataset...\n")

    attendance_df = generate_attendance_dataset()

    save_attendance(attendance_df)