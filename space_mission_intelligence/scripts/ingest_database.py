from pathlib import Path
import json
import sqlite3
import sys
from datetime import datetime, timezone
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN_FILE = ROOT / "data" / "processed" / "missions_clean.csv"
REPORT_FILE = ROOT / "data" / "processed" / "quality_report.json"
DB_FILE = ROOT / "data" / "database" / "space_intelligence.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS missions (
    mission_id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_row_number INTEGER NOT NULL,
    country TEXT NOT NULL,
    year INTEGER NOT NULL CHECK(year BETWEEN 1900 AND 2100),
    mission_name TEXT NOT NULL,
    mission_type TEXT,
    launch_site TEXT,
    satellite_type TEXT,
    budget_billion_usd REAL CHECK(budget_billion_usd IS NULL OR budget_billion_usd >= 0),
    success_rate REAL CHECK(success_rate IS NULL OR success_rate BETWEEN 0 AND 100),
    technology_used TEXT,
    environmental_impact TEXT,
    collaborating_countries TEXT,
    duration_days REAL CHECK(duration_days IS NULL OR duration_days > 0)
);
CREATE INDEX IF NOT EXISTS idx_missions_year ON missions(year);
CREATE INDEX IF NOT EXISTS idx_missions_country ON missions(country);
CREATE INDEX IF NOT EXISTS idx_missions_type ON missions(mission_type);
CREATE INDEX IF NOT EXISTS idx_missions_technology ON missions(technology_used);
CREATE TABLE IF NOT EXISTS data_quality (
    quality_id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT NOT NULL,
    report_json TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS data_sources (
    source_id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_name TEXT NOT NULL,
    source_url TEXT NOT NULL,
    downloaded_at TEXT NOT NULL,
    source_file TEXT NOT NULL,
    licence_status TEXT NOT NULL,
    notes TEXT
);
"""

def ingest():
    if not CLEAN_FILE.exists():
        raise FileNotFoundError("Cleaned CSV is missing. Run: python -m scripts.preprocess_data")
    if not REPORT_FILE.exists():
        raise FileNotFoundError("Quality report is missing. Run preprocessing first.")

    df = pd.read_csv(CLEAN_FILE)
    required_rows = int(__import__("os").environ.get("MIN_DATASET_ROWS", "2000"))
    if len(df) < required_rows:
        raise ValueError(f"Only {len(df)} records available; minimum required is {required_rows}.")

    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(SCHEMA)
        conn.execute("DELETE FROM missions")
        insert_sql = """
            INSERT INTO missions (
                source_row_number, country, year, mission_name, mission_type, launch_site,
                satellite_type, budget_billion_usd, success_rate, technology_used,
                environmental_impact, collaborating_countries, duration_days
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        columns = [
            "source_row_number", "country", "year", "mission_name", "mission_type",
            "launch_site", "satellite_type", "budget_billion_usd", "success_rate",
            "technology_used", "environmental_impact", "collaborating_countries", "duration_days"
        ]
        records = []
        for row in df[columns].itertuples(index=False, name=None):
            records.append(tuple(None if pd.isna(v) else v.item() if hasattr(v, "item") else v for v in row))
        conn.executemany(insert_sql, records)

        report = json.loads(REPORT_FILE.read_text(encoding="utf-8"))
        conn.execute(
            "INSERT INTO data_quality(created_at, report_json) VALUES (?, ?)",
            (datetime.now(timezone.utc).isoformat(), json.dumps(report))
        )
        conn.execute(
            """INSERT INTO data_sources(source_name, source_url, downloaded_at, source_file, licence_status, notes)
               VALUES (?, ?, ?, ?, ?, ?)""",
            ("Global Space Exploration Dataset (2000–2025)",
             "https://www.kaggle.com/datasets/atharvasoundankar/global-space-exploration-dataset-2000-2025",
             datetime.now(timezone.utc).date().isoformat(),
             "global_space_exploration.csv",
             "VERIFY ON KAGGLE BEFORE SUBMISSION",
             "Record count, provenance and licence must be checked against the downloaded dataset and Kaggle metadata.")
        )
        conn.commit()

    with sqlite3.connect(DB_FILE) as conn:
        count = conn.execute("SELECT COUNT(*) FROM missions").fetchone()[0]
        integrity = conn.execute("PRAGMA integrity_check").fetchone()[0]
    print(f"Database created: {DB_FILE}")
    print(f"Rows ingested: {count:,}")
    print(f"SQLite integrity check: {integrity}")

if __name__ == "__main__":
    ingest()
