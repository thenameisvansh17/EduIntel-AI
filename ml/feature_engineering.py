"""
=========================================================
EduIntel AI
Feature Engineering

Phase 12
=========================================================
"""

from pathlib import Path

import pandas as pd
from sklearn.preprocessing import LabelEncoder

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
# Load Dataset
# ==========================================================

def load_master_dataset():

    return pd.read_csv(
        OUTPUT_DIR / "master_dataset.csv"
    )
# ==========================================================
# Feature Engineering
# ==========================================================

def create_features():
    """
    Create AI-ready features.
    """

    df = load_master_dataset()

    # ------------------------------------------------------
    # Select useful columns
    # ------------------------------------------------------

    selected_columns = [

        "gender",

        "age",

        "class",

        "attendance_percentage",

        "payment_status",

        "percentage",

        "grade",

        "result",

    ]

    df = df[selected_columns].copy()

    # ------------------------------------------------------
    # Encode Categorical Columns
    # ------------------------------------------------------

    encoder = LabelEncoder()

    categorical_columns = [

        "gender",

        "class",

        "payment_status",

        "grade",

        "result",

    ]

    for column in categorical_columns:

        df[column] = encoder.fit_transform(
            df[column]
        )

    return df

# ==========================================================
# Save Engineered Dataset
# ==========================================================

def save_features(df: pd.DataFrame):
    """
    Save engineered dataset.
    """

    output_file = OUTPUT_DIR / "features.csv"

    df.to_csv(output_file, index=False)

    print("\nFeature Engineering Completed.\n")

    print("=" * 60)
    print("Features Dataset Generated Successfully")
    print("=" * 60)
    print(f"Location : {output_file}")
    print(f"Total Records : {len(df)}")
    print("=" * 60)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("\nGenerating AI Features...\n")

    features_df = create_features()

    save_features(features_df)