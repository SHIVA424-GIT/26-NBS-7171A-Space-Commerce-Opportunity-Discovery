
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MIN_DATASET_ROWS=2000

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Validating, cleaning and loading the static source file during image build.
RUN python -m scripts.build_database

EXPOSE 5000

RUN useradd --create-home appuser && chown -R appuser:appuser /app
USER appuser

CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "run:app"]



