import sqlite3
import pytest
from app import create_app

@pytest.fixture()
def app(tmp_path):
    db_path = tmp_path / "test.sqlite"
    conn = sqlite3.connect(db_path)
    conn.executescript("""
    CREATE TABLE missions (
      mission_id INTEGER PRIMARY KEY, source_row_number INTEGER NOT NULL,
      country TEXT NOT NULL, year INTEGER NOT NULL, mission_name TEXT NOT NULL,
      mission_type TEXT, launch_site TEXT, satellite_type TEXT, budget_billion_usd REAL,
      success_rate REAL, technology_used TEXT, environmental_impact TEXT,
      collaborating_countries TEXT, duration_days REAL
    );
    CREATE TABLE data_quality (quality_id INTEGER PRIMARY KEY, created_at TEXT, report_json TEXT);
    INSERT INTO missions VALUES (1,2,'India',2020,'Test Mission','Unmanned','Test Site','Research',2.5,95,'Solar Propulsion','Low','India, UK',120);
    """)
    conn.commit()
    conn.close()
    app = create_app({"TESTING": True, "DATABASE": str(db_path), "MIN_DATASET_ROWS": 1})
    yield app

@pytest.fixture()
def client(app):
    return app.test_client()
