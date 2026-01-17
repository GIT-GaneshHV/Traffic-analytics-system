import os

structure = [
    "backend/app/database",
    "backend/app/services",
    "backend/app/api",
    "backend/app/ml",
    "frontend",
    "scheduler"
]

files = [
    "backend/app/main.py",
    "backend/app/config.py",
    "backend/app/database/postgres.py",
    "backend/app/database/mongodb.py",
    "backend/app/database/models.sql",
    "backend/app/services/tomtom_service.py",
    "backend/app/services/traffic_ingestion.py",
    "backend/app/services/feature_engineering.py",
    "backend/app/api/routes.py",
    "backend/app/api/schemas.py",
    "backend/app/ml/lstm_model.py",
    "backend/app/ml/train.py",
    "backend/app/ml/predict.py",
    "backend/requirements.txt",
    "backend/Dockerfile",
    "frontend/index.html",
    "frontend/map.js",
    "frontend/styles.css",
    "scheduler/ingest_cron.py",
    "scheduler/Dockerfile",
    "docker-compose.yml",
    "README.md"
]

for folder in structure:
    os.makedirs(folder, exist_ok=True)

for file in files:
    with open(file, "w") as f:
        pass

print("✅ Project structure generated successfully")
