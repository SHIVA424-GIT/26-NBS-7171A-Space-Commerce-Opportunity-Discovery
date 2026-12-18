# Space Mission Intelligence and Commercial Opportunity Discovery

A local-first Flask application for exploring a static space-mission dataset. The application ingests the CSV into SQLite and serves all dashboard and analysis views from the database. It does not call external APIs or require Kaggle credentials at runtime.

## 1. Dataset

Selected source: [Global Space Exploration Dataset (2000–2025)](https://www.kaggle.com/datasets/atharvasoundankar/global-space-exploration-dataset-2000-2025).

Download the CSV from Kaggle and place it at:

`data/raw/global_space_exploration.csv`

Expected columns:

- Country
- Year
- Mission Name
- Mission Type
- Launch Site
- Satellite Type
- Budget (in Billion $)
- Success Rate (%)
- Technology Used
- Environmental Impact
- Collaborating Countries
- Duration (in Days)

The pipeline checks the exact schema and requires at least 2,000 valid, unique records by default. If the dataset has fewer records after cleaning, ingestion stops. Do not generate or duplicate records to meet the threshold.

**Academic data-quality warning:** the sample supplied for this project contains mission and launch-site labels that may be synthetic. Verify dataset provenance, the Kaggle licence, field definitions and record count before describing entries as verified real missions. The application reports patterns in the supplied file; it cannot prove that records are real or that market demand exists.

## 2. VS Code setup

Requirements: Python 3.11 or 3.12 and VS Code.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Prepare the database

After placing the CSV in `data/raw/`:

```bash
python -m scripts.preprocess_data
python -m scripts.ingest_database
```

Or run both steps:

```bash
python -m scripts.build_database
```

Outputs:
- `data/processed/missions_clean.csv`
- `data/processed/quality_report.json`
- `data/database/space_intelligence.db`

The cleaning pipeline:
- validates required columns;
- standardises whitespace;
- converts numeric fields;
- checks year, budget, success-rate and duration ranges;
- removes records missing country, mission name or year;
- removes exact duplicate rows;
- retains other missing values as SQL NULL;
- writes a quality report and refuses ingestion below the configured minimum.

## 4. Run the Flask application

```bash
python run.py
```

Open `http://127.0.0.1:5000`.

Pages:
- `/` dashboard
- `/missions/` search, filters, record details and CSV export
- `/analysis/` descriptive analysis
- `/opportunities/` transparent technology screening

The opportunity score is a heuristic combining relative technology frequency (40%) and average reported success rate (60%). It is not a measure of demand, profit, investment return or market size. Validate hypotheses with interview evidence and independent market research.

## 5. Run automated tests

```bash
pytest -q
```

Tests use a temporary SQLite database and do not need the Kaggle source file.

## 6. Docker build and run

Docker Desktop must be running. The source CSV must exist before building because the Docker image performs preprocessing and SQLite ingestion during the image build.

```bash
docker build -t space-mission-intelligence .
docker run --rm -p 5000:5000 space-mission-intelligence
```

Open `http://localhost:5000`.

The container:
- installs pinned Python dependencies;
- copies the application and static CSV into the build context;
- validates and cleans the CSV during image build;
- creates the SQLite database inside the image;
- runs Gunicorn as a non-root user;
- needs no runtime API key, Kaggle token or internet connection.

To set a production secret:

```bash
docker run --rm -p 5000:5000 -e SECRET_KEY="replace-with-a-long-random-secret" space-mission-intelligence
```

For this coursework prototype, the database is built into the image and is read by the web application. If you later add database writes, mount a persistent volume and design a backup strategy.

## 7. Data provenance and licence checklist

Before submission, record:
- Kaggle dataset author and exact dataset URL;
- date downloaded and version;
- displayed record count and actual CSV row count;
- dataset licence exactly as displayed on Kaggle;
- whether redistribution inside a private Git repository is permitted;
- any original source cited by the dataset author;
- known synthetic, estimated, missing or inconsistent fields.

If the licence does not permit redistribution, do not commit the raw dataset. For Docker reproducibility, the marker must be given a lawful way to obtain the file; explain the limitation and provide exact placement and build instructions. Do not include a Kaggle API credential.

## 8. Suggested repository structure

```text
space_mission_intelligence/
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── repositories/
│   │   └── mission_repository.py
│   ├── routes/
│   │   ├── main.py
│   │   ├── missions.py
│   │   ├── analysis.py
│   │   └── opportunities.py
│   ├── templates/
│   └── static/css/style.css
├── data/
│   ├── raw/
│   ├── processed/
│   └── database/
├── discovery/
├── scripts/
├── tests/
├── Dockerfile
├── requirements.txt
└── run.py
```

## 9. Evidence for the assessment

Capture evidence of:
1. source file and provenance/licence;
2. preprocessing terminal output and quality report;
3. SQLite row count, schema and integrity check;
4. dashboard and filtered mission search;
5. analysis and opportunity screening pages;
6. automated test results;
7. successful Docker build and container run;
8. clean build instructions in this README.

Record your final Git commit hash and repository URL in the submission. Add the module leader as a collaborator if required by the brief.
