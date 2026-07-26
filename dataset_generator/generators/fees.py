"""Fees generator module."""
"""
=========================================================
EduIntel AI
Fees Dataset Generator

Phase 6
=========================================================
"""

import random

import pandas as pd
from faker import Faker

from dataset_generator.config import (
    RANDOM_SEED,
    ACADEMIC_YEAR,
    PAYMENT_MODES,
    PAYMENT_STATUS,
    TOTAL_FEE_RANGE,
    SCHOLARSHIP_OPTIONS,
    LATE_FEE_RANGE,
)

# ==========================================================
# Initialization
# ==========================================================

fake = Faker("en_IN")
Faker.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

# ==========================================================
# Identity
# ==========================================================

def generate_fee_id(number: int) -> str:
    """
    Generate Fee ID.
    """
    return f"FEE{number:06d}"


# ==========================================================
# Fee Details
# ==========================================================

def generate_total_fee() -> int:
    """
    Generate total annual fee.
    """
    return random.randint(
        TOTAL_FEE_RANGE[0],
        TOTAL_FEE_RANGE[1]
    )


def generate_scholarship() -> int:
    """
    Scholarship percentage.
    """
    return random.choice(
        SCHOLARSHIP_OPTIONS
    )


def calculate_net_fee(
    total_fee: int,
    scholarship: int
) -> int:
    """
    Net fee after scholarship.
    """

    discount = (
        total_fee * scholarship
    ) / 100

    return int(total_fee - discount)

# ==========================================================
# Payment Details
# ==========================================================

def generate_payment_status() -> str:
    """
    Generate payment status.
    """
    return random.choice(PAYMENT_STATUS)


def generate_payment_mode() -> str:
    """
    Generate payment mode.
    """
    return random.choice(PAYMENT_MODES)


def generate_payment_date():
    """
    Generate payment date.
    """
    return fake.date_between(
        start_date="-1y",
        end_date="today"
    )


def generate_late_fee(status: str) -> int:
    """
    Generate late fee.
    """

    if status == "Pending":
        return random.randint(
            LATE_FEE_RANGE[0],
            LATE_FEE_RANGE[1]
        )

    elif status == "Partial":
        return random.randint(
            0,
            LATE_FEE_RANGE[1] // 2
        )

    return 0


def calculate_paid_amount(
    net_fee: int,
    status: str
) -> int:
    """
    Calculate paid amount.
    """

    if status == "Paid":
        return net_fee

    elif status == "Partial":
        return random.randint(
            int(net_fee * 0.30),
            int(net_fee * 0.80)
        )

    return 0


def calculate_pending_amount(
    net_fee: int,
    paid_amount: int
) -> int:
    """
    Calculate pending amount.
    """

    return net_fee - paid_amount


# ==========================================================
# Fee Generator
# ==========================================================

def generate_fee_record(
    fee_number: int,
    student_id: str
) -> dict:
    """
    Generate one fee record.
    """

    total_fee = generate_total_fee()

    scholarship = generate_scholarship()

    net_fee = calculate_net_fee(
        total_fee,
        scholarship
    )

    payment_status = generate_payment_status()

    paid_amount = calculate_paid_amount(
        net_fee,
        payment_status
    )

    pending_amount = calculate_pending_amount(
        net_fee,
        paid_amount
    )

    fee = {

        "fee_id": generate_fee_id(
            fee_number
        ),

        "student_id": student_id,

        "academic_year": ACADEMIC_YEAR,

        "total_fee": total_fee,

        "scholarship": scholarship,

        "net_fee": net_fee,

        "paid_amount": paid_amount,

        "pending_amount": pending_amount,

        "payment_date": generate_payment_date(),

        "payment_mode": generate_payment_mode(),

        "late_fee": generate_late_fee(
            payment_status
        ),

        "payment_status": payment_status,
    }

    return fee
# ==========================================================
# Multiple Fees Generator
# ==========================================================

def generate_fees_dataset() -> pd.DataFrame:
    """
    Generate fees dataset for all students.
    """

    from dataset_generator.config import OUTPUT_DIR

    students_file = OUTPUT_DIR / "students.csv"

    students_df = pd.read_csv(students_file)

    fee_records = []

    for index, row in students_df.iterrows():

        fee_records.append(
            generate_fee_record(
                index + 1,
                row["student_id"]
            )
        )

    return pd.DataFrame(fee_records)


# ==========================================================
# Save Dataset
# ==========================================================

def save_fees(df: pd.DataFrame):
    """
    Save fees dataset to CSV.
    """

    from dataset_generator.config import OUTPUT_DIR

    output_file = OUTPUT_DIR / "fees.csv"

    df.to_csv(output_file, index=False)

    print("\nGenerating fees completed...\n")

    print("=" * 60)
    print("Fees Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Records : {len(df)}")
    print("=" * 60)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("\nGenerating Fees Dataset...\n")

    fees_df = generate_fees_dataset()

    save_fees(fees_df)