import pandas as pd
import pytest
from scripts.preprocess_data import REQUIRED, run_preprocessing

def test_preprocessing_rejects_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    pd.DataFrame({"Country": ["India"]}).to_csv(path, index=False)
    with pytest.raises(ValueError, match="schema mismatch"):
        run_preprocessing(path, minimum_rows=1)

def test_preprocessing_enforces_minimum_rows(tmp_path):
    path = tmp_path / "small.csv"
    row = {
        "Country": "India", "Year": 2020, "Mission Name": "Mission A",
        "Mission Type": "Unmanned", "Launch Site": "Site A", "Satellite Type": "Research",
        "Budget (in Billion $)": 1.5, "Success Rate (%)": 90,
        "Technology Used": "Solar", "Environmental Impact": "Low",
        "Collaborating Countries": "India", "Duration (in Days)": 100
    }
    pd.DataFrame([row]).to_csv(path, index=False)
    with pytest.raises(ValueError, match="required minimum"):
        run_preprocessing(path, minimum_rows=2)
