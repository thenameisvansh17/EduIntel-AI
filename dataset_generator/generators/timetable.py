"""
=========================================================
EduIntel AI
Timetable Dataset Generator

Phase 8
=========================================================
"""

import random

import pandas as pd

from dataset_generator.config import (
    RANDOM_SEED,
    CLASSES,
    SECTIONS,
    WEEKDAYS,
    PERIODS,
    SUBJECTS,
    OUTPUT_DIR,
)

random.seed(RANDOM_SEED)

# ==========================================================
# Identity
# ==========================================================

def generate_timetable_id(number: int) -> str:
    """
    Generate Timetable ID.
    """
    return f"TTB{number:06d}"


# ==========================================================
# Teacher Mapping
# ==========================================================

def load_teachers():
    """
    Load teachers dataset.
    """

    teachers_df = pd.read_csv(
        OUTPUT_DIR / "teachers.csv"
    )

    teacher_map = {}

    for subject in SUBJECTS:

        subject_teachers = teachers_df[
            teachers_df["subject"] == subject
        ]

        teacher_map[subject] = list(
            subject_teachers["teacher_id"]
        )

    return teacher_map


# ==========================================================
# Room Generator
# ==========================================================

def generate_room_number(student_class: str) -> str:
    """
    Generate classroom number.
    """

    room = random.randint(1, 8)

    return f"{student_class}-{room}"

# ==========================================================
# Timetable Generator
# ==========================================================

def generate_timetable_dataset() -> pd.DataFrame:
    """
    Generate timetable dataset.
    """

    teacher_map = load_teachers()

    timetable_records = []

    timetable_number = 1

    for student_class in CLASSES:

        for section in SECTIONS:

            for day in WEEKDAYS:

                available_subjects = SUBJECTS.copy()

                random.shuffle(available_subjects)

                subject_index = 0

                for period in PERIODS:

                    if period == "Lunch Break":

                        timetable_records.append({

                            "timetable_id": generate_timetable_id(
                                timetable_number
                            ),

                            "class": student_class,

                            "section": section,

                            "day": day,

                            "period": period,

                            "subject": "Lunch",

                            "teacher_id": "",

                            "room_no": generate_room_number(
                                student_class
                            )

                        })

                    else:

                        subject = available_subjects[
                            subject_index % len(SUBJECTS)
                        ]

                        teachers = teacher_map.get(
                            subject,
                            []
                        )

                        teacher_id = ""

                        if teachers:
                            teacher_id = random.choice(
                                teachers
                            )

                        timetable_records.append({

                            "timetable_id": generate_timetable_id(
                                timetable_number
                            ),

                            "class": student_class,

                            "section": section,

                            "day": day,

                            "period": period,

                            "subject": subject,

                            "teacher_id": teacher_id,

                            "room_no": generate_room_number(
                                student_class
                            )

                        })

                        subject_index += 1

                    timetable_number += 1

    return pd.DataFrame(timetable_records)
# ==========================================================
# Save Dataset
# ==========================================================

def save_timetable(df: pd.DataFrame):
    """
    Save timetable dataset to CSV.
    """

    output_file = OUTPUT_DIR / "timetable.csv"

    df.to_csv(output_file, index=False)

    print("\nGenerating timetable completed...\n")

    print("=" * 60)
    print("Timetable Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Records : {len(df)}")
    print("=" * 60)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("\nGenerating Timetable Dataset...\n")

    timetable_df = generate_timetable_dataset()

    save_timetable(timetable_df)