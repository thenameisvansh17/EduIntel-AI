"""
=========================================================
EduIntel AI
Student Dataset Generator

Phase 1
Identity + Personal Information
=========================================================
"""

import random
from datetime import date, timedelta
from collections import defaultdict

import pandas as pd
from faker import Faker

from dataset_generator.config import (
    RANDOM_SEED,
    CLASS_AGE_MAPPING,
    BLOOD_GROUPS,
    GENDERS,
    CITY_STATE_MAPPING,
    CLASSES,
    SECTIONS,
    HOUSES,
)

# ==========================================================
# Initialization
# ==========================================================

fake = Faker("en_IN")
Faker.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

# ==========================================================
# Roll Number Generator
# ==========================================================

class RollNumberGenerator:
    """Generate roll numbers for each class-section."""

    def __init__(self):
        self.counter = defaultdict(int)

    def generate(self, student_class: str, section: str) -> str:
        key = (student_class, section)
        self.counter[key] += 1
        return f"{student_class}{section}{self.counter[key]:03d}"


# ==========================================================
# Identity Functions
# ==========================================================

def generate_student_id(number: int) -> str:
    return f"STU{number:06d}"


def generate_admission_number(number: int) -> str:
    return f"ADM2026{number:05d}"


def generate_parent_id(number: int) -> str:
    return f"PAR{number:06d}"


# ==========================================================
# Personal Information
# ==========================================================

def generate_gender() -> str:
    return random.choice(GENDERS)


def generate_name(gender: str):

    if gender == "Male":
        first_name = fake.first_name_male()
    else:
        first_name = fake.first_name_female()

    last_name = fake.last_name()

    return first_name, last_name


def generate_age(student_class: str) -> int:

    min_age, max_age = CLASS_AGE_MAPPING[student_class]

    return random.randint(min_age, max_age)


def generate_dob(age: int):

    today = date.today()

    birth_year = today.year - age

    start_date = date(birth_year, 1, 1)

    end_date = date(birth_year, 12, 31)

    random_days = random.randint(
        0,
        (end_date - start_date).days
    )

    return start_date + timedelta(days=random_days)


def generate_blood_group() -> str:
    return random.choice(BLOOD_GROUPS)


# ==========================================================
# Contact Information
# ==========================================================

def generate_phone() -> str:
    return fake.numerify("9#########")


def generate_email(first_name: str, last_name: str) -> str:

    domains = [
        "gmail.com",
        "outlook.com",
        "yahoo.com",
        "student.edu"
    ]

    domain = random.choice(domains)

    return (
        f"{first_name.lower()}."
        f"{last_name.lower()}@{domain}"
    )


def generate_city_state():

    city = random.choice(
        list(CITY_STATE_MAPPING.keys())
    )

    state = CITY_STATE_MAPPING[city]

    return city, state


def generate_address() -> str:
    return fake.street_address()


def generate_pincode() -> str:
    return fake.postcode()


# ==========================================================
# Academic Information
# ==========================================================

def generate_house() -> str:
    return random.choice(HOUSES)


def generate_admission_date():
    return fake.date_between(
        start_date="-5y",
        end_date="today"
    )


def generate_status() -> str:
    return "Active"


# ==========================================================
# Student Generator
# ==========================================================

def generate_student(
    student_number: int,
    roll_generator: RollNumberGenerator
) -> dict:

    student_class = random.choice(CLASSES)
    section = random.choice(SECTIONS)

    gender = generate_gender()

    first_name, last_name = generate_name(gender)

    age = generate_age(student_class)

    dob = generate_dob(age)

    city, state = generate_city_state()

    student = {

        "student_id": generate_student_id(student_number),

        "admission_no": generate_admission_number(student_number),

        "roll_no": roll_generator.generate(
            student_class,
            section
        ),

        "first_name": first_name,
        "last_name": last_name,

        "gender": gender,

        "age": age,

        "dob": dob,

        "blood_group": generate_blood_group(),

        "phone": generate_phone(),

        "email": generate_email(
            first_name,
            last_name
        ),

        "address": generate_address(),

        "city": city,

        "state": state,

        "pincode": generate_pincode(),

        "class": student_class,

        "section": section,

        "house": generate_house(),

        "parent_id": generate_parent_id(
            student_number
        ),

        "admission_date": generate_admission_date(),

        "status": generate_status(),

    }

    return student
# ==========================================================
# Multiple Students Generator
# ==========================================================

def generate_students(total_students: int) -> pd.DataFrame:
    """
    Generate complete students dataset.
    """

    roll_generator = RollNumberGenerator()

    students = []

    for student_number in range(1, total_students + 1):

        students.append(
            generate_student(
                student_number,
                roll_generator
            )
        )

    return pd.DataFrame(students)


# ==========================================================
# Save Dataset
# ==========================================================

def save_students(df: pd.DataFrame):

    from dataset_generator.config import OUTPUT_DIR

    output_file = OUTPUT_DIR / "students.csv"

    df.to_csv(output_file, index=False)

    print("\nGenerating students completed...\n")

    print("=" * 60)
    print("Students Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Students : {len(df)}")
    print("=" * 60)
# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    from dataset_generator.config import NUMBER_OF_STUDENTS

    print(f"\nGenerating {NUMBER_OF_STUDENTS} students...\n")

    students_df = generate_students(NUMBER_OF_STUDENTS)

    save_students(students_df)