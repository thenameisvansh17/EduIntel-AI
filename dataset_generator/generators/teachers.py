"""Teacher generator module."""
"""
=========================================================
EduIntel AI
Teacher Dataset Generator

Phase 3
=========================================================
"""

import random
from datetime import date, timedelta

import pandas as pd
from faker import Faker

from dataset_generator.config import (
    RANDOM_SEED,
    GENDERS,
    CITY_STATE_MAPPING,
    QUALIFICATIONS,
    DEPARTMENTS,
    SUBJECTS,
    TEACHER_STATUS,
)

# ==========================================================
# Initialization
# ==========================================================

fake = Faker("en_IN")
Faker.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

# ==========================================================
# Identity Functions
# ==========================================================

def generate_teacher_id(number: int) -> str:
    """
    Generate Teacher ID.
    """
    return f"TCH{number:06d}"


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


def generate_age() -> int:
    """
    Teacher age between 23 and 60 years.
    """
    return random.randint(23, 60)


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


# ==========================================================
# Contact Information
# ==========================================================

def generate_phone():
    return fake.numerify("9#########")


def generate_email(first_name: str, last_name: str):

    domains = [
        "gmail.com",
        "outlook.com",
        "yahoo.com",
        "school.edu"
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


def generate_address():
    return fake.street_address().replace("\n", ", ")


def generate_pincode():
    return fake.postcode()


# ==========================================================
# Professional Information
# ==========================================================

def generate_qualification():
    return random.choice(QUALIFICATIONS)


def generate_department():
    return random.choice(DEPARTMENTS)


def generate_subject(department):

    return random.choice(
        SUBJECTS[department]
    )


def generate_experience():

    return random.randint(1, 35)


def generate_salary(experience):

    base = 30000

    increment = experience * 2500

    return base + increment


def generate_joining_date():

    return fake.date_between(
        start_date="-15y",
        end_date="today"
    )


def generate_status():

    return random.choice(
        TEACHER_STATUS
    )

# ==========================================================
# Teacher Generator
# ==========================================================

def generate_teacher(teacher_number: int) -> dict:
    """
    Generate one complete teacher record.
    """

    gender = generate_gender()

    first_name, last_name = generate_name(gender)

    age = generate_age()

    dob = generate_dob(age)

    city, state = generate_city_state()

    department = generate_department()

    subject = generate_subject(department)

    experience = generate_experience()

    salary = generate_salary(experience)

    teacher = {

        "teacher_id": generate_teacher_id(
            teacher_number
        ),

        "first_name": first_name,

        "last_name": last_name,

        "gender": gender,

        "age": age,

        "dob": dob,

        "phone": generate_phone(),

        "email": generate_email(
            first_name,
            last_name
        ),

        "address": generate_address(),

        "city": city,

        "state": state,

        "pincode": generate_pincode(),

        "qualification": generate_qualification(),

        "department": department,

        "subject": subject,

        "experience": experience,

        "salary": salary,

        "joining_date": generate_joining_date(),

        "status": generate_status(),
    }

    return teacher


# ==========================================================
# Multiple Teachers Generator
# ==========================================================

def generate_teachers(total_teachers: int) -> pd.DataFrame:
    """
    Generate complete teachers dataset.
    """

    teachers = []

    for teacher_number in range(1, total_teachers + 1):

        teachers.append(
            generate_teacher(
                teacher_number
            )
        )

    return pd.DataFrame(teachers)

# ==========================================================
# Save Dataset
# ==========================================================

def save_teachers(df: pd.DataFrame):
    """
    Save teachers dataset to CSV.
    """

    from dataset_generator.config import OUTPUT_DIR

    output_file = OUTPUT_DIR / "teachers.csv"

    df.to_csv(output_file, index=False)

    print("\nGenerating teachers completed...\n")

    print("=" * 60)
    print("Teachers Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Teachers : {len(df)}")
    print("=" * 60)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    from dataset_generator.config import NUMBER_OF_STUDENTS

    print(f"\nGenerating {NUMBER_OF_STUDENTS} teachers...\n")

    teachers_df = generate_teachers(NUMBER_OF_STUDENTS)

    save_teachers(teachers_df)
    