"""
=========================================================
EduIntel AI
Exam Dataset Generator

Phase 7
=========================================================
"""

import random

import pandas as pd

from dataset_generator.config import (
    RANDOM_SEED,
    OUTPUT_DIR,
    EXAM_TYPES,
    ACADEMIC_YEAR,
)

random.seed(RANDOM_SEED)

# ==========================================================
# Identity
# ==========================================================

def generate_exam_id(number: int) -> str:
    """
    Generate Exam ID.
    """
    return f"EXM{number:06d}"


# ==========================================================
# Marks Variation
# ==========================================================

def vary_marks(mark: int, exam_type: str) -> int:
    """
    Generate realistic marks based on exam type.
    """

    if exam_type == "Unit Test":
        variation = random.randint(-10, 5)

    elif exam_type == "Mid Term":
        variation = random.randint(-5, 5)

    else:  # Final Exam
        variation = random.randint(-3, 3)

    new_mark = mark + variation

    return max(0, min(100, new_mark))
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
# Exam Dataset Generator
# ==========================================================

def generate_exam_dataset() -> pd.DataFrame:
    """
    Generate exam dataset using marks.csv.
    """

    marks_df = pd.read_csv(
        OUTPUT_DIR / "marks.csv"
    )

    exam_records = []

    exam_number = 1

    subjects = [
        "english",
        "hindi",
        "mathematics",
        "science",
        "social_science",
        "computer",
    ]

    for _, row in marks_df.iterrows():

        for exam_type in EXAM_TYPES:

            record = {
                "exam_id": generate_exam_id(
                    exam_number
                ),
                "student_id": row["student_id"],
                "academic_year": ACADEMIC_YEAR,
                "exam_type": exam_type,
            }

            total = 0

            for subject in subjects:

                mark = vary_marks(
                    int(row[subject]),
                    exam_type
                )

                record[subject] = mark

                total += mark

            percentage = round(
                total / len(subjects),
                2
            )

            record["total"] = total
            record["percentage"] = percentage
            record["grade"] = calculate_grade(
                percentage
            )
            record["result"] = calculate_result(
                percentage
            )

            record["exam_date"] = (
                pd.Timestamp.today()
                - pd.Timedelta(
                    days=random.randint(1, 365)
                )
            ).date()

            exam_records.append(record)

            exam_number += 1

    return pd.DataFrame(exam_records)
# ==========================================================
# Save Dataset
# ==========================================================

def save_exams(df: pd.DataFrame):
    """
    Save exams dataset to CSV.
    """

    output_file = OUTPUT_DIR / "exams.csv"

    df.to_csv(output_file, index=False)

    print("\nGenerating exams completed...\n")

    print("=" * 60)
    print("Exams Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Records : {len(df)}")
    print("=" * 60)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("\nGenerating Exams Dataset...\n")

    exams_df = generate_exam_dataset()

    save_exams(exams_df)