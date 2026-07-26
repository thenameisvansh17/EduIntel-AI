"""
=========================================================
EduIntel AI
Student Performance Prediction Model

Phase 12
=========================================================
"""

from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import train_test_split

# ==========================================================
# Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = (
    PROJECT_ROOT
    / "dataset_generator"
    / "output"
)

MODELS_DIR = (
    PROJECT_ROOT
    / "models"
)

MODELS_DIR.mkdir(exist_ok=True)

# ==========================================================
# Load Features
# ==========================================================

def load_features():

    return pd.read_csv(
        OUTPUT_DIR / "features.csv"
    )

# ==========================================================
# Prepare Training Data
# ==========================================================

def prepare_training_data():
    """
    Prepare X and y for model training.
    """

    df = load_features()

    X = df.drop(
        columns=[
            "percentage"
        ]
    )

    y = df["percentage"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    return (
        X_train,
        X_test,
        y_train,
        y_test
    )


# ==========================================================
# Train Random Forest Model
# ==========================================================

def train_model():

    (
        X_train,
        X_test,
        y_train,
        y_test
    ) = prepare_training_data()

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    model.fit(
        X_train,
        y_train
    )

    predictions = model.predict(
        X_test
    )

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    mse = mean_squared_error(
        y_test,
        predictions
    )

    rmse = mse ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    print("\nModel Evaluation\n")

    print(f"MAE  : {mae:.2f}")
    print(f"MSE  : {mse:.2f}")
    print(f"RMSE : {rmse:.2f}")
    print(f"R²   : {r2:.4f}")

    return model
# ==========================================================
# Save Model
# ==========================================================

def save_model(model):
    """
    Save trained model.
    """

    model_path = MODELS_DIR / "performance_model.pkl"

    joblib.dump(
        model,
        model_path
    )

    print("\nModel Saved Successfully")
    print(f"Location : {model_path}")


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("\nTraining Student Performance Model...\n")

    model = train_model()

    save_model(model)

    print("\nTraining Completed Successfully.")