"""Smoke tests for the vehicles dashboard."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_COLUMNS = {
    "price",
    "model_year",
    "model",
    "condition",
    "cylinders",
    "fuel",
    "odometer",
    "transmission",
    "type",
    "paint_color",
    "is_4wd",
    "date_posted",
    "days_listed",
}


def load_data() -> pd.DataFrame:
    return pd.read_csv(ROOT / "vehicles.csv")


def test_dataset_exists_and_has_required_columns():
    assert (ROOT / "vehicles.csv").exists()
    df = load_data()
    assert REQUIRED_COLUMNS.issubset(df.columns)


def test_dataset_is_not_empty():
    df = load_data()
    assert len(df) > 0


def test_price_and_odometer_have_numeric_values():
    df = load_data()
    for column in ("price", "odometer"):
        numeric = pd.to_numeric(df[column], errors="coerce")
        assert numeric.notna().any()


def test_manufacturer_and_condition_have_values():
    df = load_data()
    assert df["model"].dropna().apply(lambda value: str(value).split()[0]).notna().any()
    assert df["condition"].notna().any()


def test_app_compiles():
    source = (ROOT / "app.py").read_text(encoding="utf-8")
    compile(source, "app.py", "exec")


def test_requirements_are_pinned():
    lines = [
        line.strip()
        for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    assert lines
    assert all("==" in line for line in lines)
