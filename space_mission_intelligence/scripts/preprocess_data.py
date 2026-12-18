from pathlib import Path
import json
import re
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "global_space_exploration.csv"
PROCESSED_DIR = ROOT / "data" / "processed"
CLEAN_FILE = PROCESSED_DIR / "missions_clean.csv"
REPORT_FILE = PROCESSED_DIR / "quality_report.json"

REQUIRED = [
    "Country", "Year", "Mission Name", "Mission Type", "Launch Site",
    "Satellite Type", "Budget (in Billion $)", "Success Rate (%)",
    "Technology Used", "Environmental Impact", "Collaborating Countries",
    "Duration (in Days)"
]
RENAME = {
    "Country": "country", "Year": "year", "Mission Name": "mission_name",
    "Mission Type": "mission_type", "Launch Site": "launch_site",
    "Satellite Type": "satellite_type", "Budget (in Billion $)": "budget_billion_usd",
    "Success Rate (%)": "success_rate", "Technology Used": "technology_used",
    "Environmental Impact": "environmental_impact",
    "Collaborating Countries": "collaborating_countries",
    "Duration (in Days)": "duration_days"
}
TEXT_COLUMNS = ["country", "mission_name", "mission_type", "launch_site", "satellite_type",
                "technology_used", "environmental_impact", "collaborating_countries"]

def clean_text(value):
    if pd.isna(value):
        return None
    value = re.sub(r"\s+", " ", str(value)).strip()
    return value if value else None

def run_preprocessing(input_file=RAW_FILE, minimum_rows=2000):
    input_file = Path(input_file)
    if not input_file.exists():
        raise FileNotFoundError(
            f"Dataset not found: {input_file}\n"
            "Download the Kaggle CSV and save it as data/raw/global_space_exploration.csv."
        )

    raw = pd.read_csv(input_file, encoding="utf-8-sig", low_memory=False)
    raw.columns = [str(c).strip() for c in raw.columns]
    missing_columns = [c for c in REQUIRED if c not in raw.columns]
    if missing_columns:
        raise ValueError(f"Dataset schema mismatch. Missing columns: {missing_columns}. Found: {list(raw.columns)}")

    df = raw[REQUIRED].rename(columns=RENAME).copy()
    source_rows = len(df)
    df.insert(0, "source_row_number", range(2, source_rows + 2))

    for col in TEXT_COLUMNS:
        df[col] = df[col].map(clean_text)

    numeric_columns = ["year", "budget_billion_usd", "success_rate", "duration_days"]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    missing_before = {col: int(df[col].isna().sum()) for col in df.columns}
    duplicate_rows = int(df.duplicated(subset=[c for c in df.columns if c != "source_row_number"]).sum())

    invalid_year = df["year"].notna() & ~df["year"].between(1900, 2100)
    invalid_budget = df["budget_billion_usd"].notna() & (df["budget_billion_usd"] < 0)
    invalid_success = df["success_rate"].notna() & ~df["success_rate"].between(0, 100)
    invalid_duration = df["duration_days"].notna() & (df["duration_days"] <= 0)
    invalid_counts = {
        "year_out_of_range": int(invalid_year.sum()),
        "negative_budget": int(invalid_budget.sum()),
        "success_rate_out_of_range": int(invalid_success.sum()),
        "non_positive_duration": int(invalid_duration.sum())
    }

    df.loc[invalid_year, "year"] = pd.NA
    df.loc[invalid_budget, "budget_billion_usd"] = pd.NA
    df.loc[invalid_success, "success_rate"] = pd.NA
    df.loc[invalid_duration, "duration_days"] = pd.NA

    critical_missing = df[["country", "mission_name", "year"]].isna().any(axis=1)
    removed_critical = int(critical_missing.sum())
    df = df.loc[~critical_missing].copy()

    # Removing exact duplicate records while preserving the first source-row reference.
    duplicate_mask = df.duplicated(subset=[c for c in df.columns if c != "source_row_number"], keep="first")
    removed_duplicates_after_validation = int(duplicate_mask.sum())
    df = df.loc[~duplicate_mask].copy()

    df["year"] = df["year"].astype("int64")
    df["budget_billion_usd"] = df["budget_billion_usd"].astype("float64")
    df["success_rate"] = df["success_rate"].astype("float64")
    df["duration_days"] = df["duration_days"].astype("float64")

    if len(df) < minimum_rows:
        raise ValueError(
            f"Only {len(df):,} valid unique records remain; the required minimum is {minimum_rows:,}. "
            "Do not fabricate rows. Obtain an additional legitimate static dataset or discuss the limitation."
        )

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_FILE, index=False)

    report = {
        "source_file": input_file.name,
        "source_rows": source_rows,
        "valid_unique_rows": int(len(df)),
        "columns": REQUIRED,
        "missing_values_before_cleaning": missing_before,
        "invalid_values": invalid_counts,
        "rows_removed_for_missing_critical_fields": removed_critical,
        "duplicate_rows_detected_before_cleaning": duplicate_rows,
        "duplicate_rows_removed": removed_duplicates_after_validation,
        "missing_values_after_cleaning": {col: int(df[col].isna().sum()) for col in df.columns},
        "year_range": [int(df["year"].min()), int(df["year"].max())],
        "quality_rules": [
            "Country, mission name and year are required",
            "Year must be between 1900 and 2100",
            "Budget cannot be negative",
            "Success rate must be between 0 and 100",
            "Duration must be positive",
            "Exact duplicate records are removed",
            "Other missing values are retained as NULL rather than fabricated"
        ]
    }
    REPORT_FILE.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"Cleaned dataset: {CLEAN_FILE}")
    return report

if __name__ == "__main__":
    run_preprocessing()
