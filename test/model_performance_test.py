from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "csv" / "sleep_debt_screen_time.csv"
MODEL_PATH = PROJECT_ROOT / "artifacts" / "sleep_debt_pipeline.joblib"

# O valor minimo que achei foi de 0.45 entao coloquei 0.40 pra ter uma margem de segurança
MIN_F1_MACRO = 0.40

FEATURES = [
    "age",
    "gender",
    "chronotype",
    "occupation",
    "bedtime_hour",
    "screen_time_before_bed_min",
    "primary_app_category",
    "screen_brightness_pct",
    "blue_light_filter_on",
    "caffeine_intake_mg",
    "caffeine_last_hour",
    "physical_activity_min",
    "room_temperature_f",
    "ambient_noise_db",
]


def test_model_meets_minimum_macro_f1():
    data = pd.read_csv(DATASET_PATH)

    data["sleep_debt_3class"] = data["sleep_debt_category"].replace({
        "Moderate": "Moderate/Severe",
        "Severe": "Moderate/Severe",
    })

    X = data[FEATURES]
    y = data["sleep_debt_3class"]

    _, X_test, _, y_test = train_test_split(
        X,
        y,
        test_size=0.4,
        random_state=42,
        stratify=y,
    )

    model = joblib.load(MODEL_PATH)
    predictions = model.predict(X_test)

    score = f1_score(
        y_test,
        predictions,
        average="macro",
        zero_division=0,
    )

    assert score >= MIN_F1_MACRO, (
        f"F1 macro abaixo do mínimo: {score:.3f} < {MIN_F1_MACRO:.3f}"
    )