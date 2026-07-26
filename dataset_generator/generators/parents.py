"""Parent generator module."""
"""
=========================================================
EduIntel AI
Parent Dataset Generator

Phase 2
=========================================================
"""

import random

import pandas as pd
from faker import Faker

from dataset_generator.config import (
    RANDOM_SEED,
    CITY_STATE_MAPPING,
    OCCUPATIONS,
)
# ==========================================================
# Initialization
# ==========================================================

fake = Faker("en_IN")
Faker.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)
# ==========================================================
# Parent Identity
# ==========================================================

def generate_parent_id(number: int) -> str:
    """
    Generate Parent ID.
    """

    return f"PAR{number:06d}"
# ==========================================================
# Parent Names
# ==========================================================

def generate_father_name():

    return (
        fake.first_name_male()
        + " "
        + fake.last_name()
    )


def generate_mother_name():

    return (
        fake.first_name_female()
        + " "
        + fake.last_name()
    )
# ==========================================================
# Contact Information
# ==========================================================

def generate_phone():

    return fake.numerify("9#########")

def generate_address():
    return fake.street_address().replace("\n", ", ")

def generate_email(first_name: str, last_name: str):
    """
    Generate parent email.
    """

    domains = [
        "gmail.com",
        "outlook.com",
        "yahoo.com"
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


def generate_pincode():

    return fake.postcode()
# ==========================================================
# Occupation & Income
# ==========================================================

def generate_occupation() -> str:
    """Generate random occupation."""
    return random.choice(OCCUPATIONS)


def generate_annual_income() -> int:
    """Generate annual family income."""
    return random.randint(250000, 2500000)

# ==========================================================
# Parent Generator
# ==========================================================

def generate_parent(parent_number: int) -> dict:
    """
    Generate one complete parent record.
    """

    father_first = fake.first_name_male()
    father_last = fake.last_name()

    mother_first = fake.first_name_female()
    mother_last = father_last

    city, state = generate_city_state()

    parent = {
        "parent_id": generate_parent_id(parent_number),

        "father_name": f"{father_first} {father_last}",
        "mother_name": f"{mother_first} {mother_last}",

        "father_phone": generate_phone(),
        "mother_phone": generate_phone(),

        "father_email": generate_email(
            father_first,
            father_last
        ),

        "mother_email": generate_email(
            mother_first,
            mother_last
        ),

        "address": generate_address(),
        "city": city,
        "state": state,
        "pincode": generate_pincode(),

        "father_occupation": generate_occupation(),
        "mother_occupation": generate_occupation(),

        "annual_income": generate_annual_income(),
    }

    return parent

# ==========================================================
# Multiple Parents Generator
# ==========================================================

def generate_parents(total_parents: int) -> pd.DataFrame:
    """
    Generate complete parents dataset.
    """

    parents = []

    for parent_number in range(1, total_parents + 1):

        parents.append(
            generate_parent(parent_number)
        )

    return pd.DataFrame(parents)
# ==========================================================
# Save Dataset
# ==========================================================

def save_parents(df: pd.DataFrame):
    """
    Save parents dataset to CSV.
    """

    from dataset_generator.config import OUTPUT_DIR

    output_file = OUTPUT_DIR / "parents.csv"

    df.to_csv(output_file, index=False)

    print("\nGenerating parents completed...\n")

    print("=" * 60)
    print("Parents Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Parents : {len(df)}")
    print("=" * 60)

# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    from dataset_generator.config import NUMBER_OF_STUDENTS

    print(f"\nGenerating {NUMBER_OF_STUDENTS} parents...\n")

    parents_df = generate_parents(NUMBER_OF_STUDENTS)

    save_parents(parents_df)