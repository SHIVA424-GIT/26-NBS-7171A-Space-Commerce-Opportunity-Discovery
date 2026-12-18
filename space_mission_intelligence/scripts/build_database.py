from scripts.preprocess_data import run_preprocessing
from scripts.ingest_database import ingest

if __name__ == "__main__":
    run_preprocessing()
    ingest()
