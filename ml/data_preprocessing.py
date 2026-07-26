"""
=========================================================
EduIntel AI
Data Preprocessing

Phase 12
=========================================================
"""

import pandas as pd
from pathlib import Path

# ==========================================================
# Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = (
    PROJECT_ROOT
    / "dataset_generator"
    / "output"
)

# ==========================================================
# Load Datasets
# ==========================================================

def load_datasets():
    """
    Load all generated datasets.
    """

    students = pd.read_csv(
        OUTPUT_DIR / "students.csv"
    )

    attendance = pd.read_csv(
        OUTPUT_DIR / "attendance.csv"
    )

    marks = pd.read_csv(
        OUTPUT_DIR / "marks.csv"
    )

    fees = pd.read_csv(
        OUTPUT_DIR / "fees.csv"
    )

    exams = pd.read_csv(
        OUTPUT_DIR / "exams.csv"
    )

    return (
        students,
        attendance,
        marks,
        fees,
        exams,
    )

# ==========================================================
# Merge Datasets
# ==========================================================

def prepare_master_dataset():
    """
    Merge all datasets into one master dataset.
    """

    (
        students,
        attendance,
        marks,
        fees,
        exams,
    ) = load_datasets()

    # Only Final Exam records
    exams = exams[
        exams["exam_type"] == "Final Exam"
    ]

    # Merge Students + Attendance
    master = students.merge(
        attendance,
        on="student_id",
        how="left"
    )

    # Merge Marks
    master = master.merge(
        marks,
        on="student_id",
        how="left"
    )

    # Merge Fees
    master = master.merge(
        fees,
        on="student_id",
        how="left"
    )

    # Merge Final Exam
    master = master.merge(
        exams,
        on="student_id",
        how="left",
        suffixes=("", "_exam")
    )

    return master
# ==========================================================
# Clean Dataset
# ==========================================================

def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the master dataset.
    """

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing values
    df = df.fillna(0)

    return df


# ==========================================================
# Save Dataset
# ==========================================================

def save_master_dataset(df: pd.DataFrame):
    """
    Save master dataset.
    """

    output_file = OUTPUT_DIR / "master_dataset.csv"

    df.to_csv(output_file, index=False)

    print("\nMaster dataset generated successfully.\n")

    print("=" * 60)
    print("Master Dataset")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Records : {len(df)}")
    print("=" * 60)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("\nPreparing Master Dataset...\n")

    master_df = prepare_master_dataset()

    master_df = clean_dataset(master_df)

    save_master_dataset(master_df)