from django.conf import settings
from pymongo import MongoClient
import csv
from pathlib import Path

_client = None
_db = None
_patients = None


def get_client():
    global _client
    if _client is None:
        print("📌 Connecting to MongoDB Atlas...")

        # IMPORTANT FIX — Accept Atlas TLS inside Codespaces
        _client = MongoClient(
            settings.MONGO_URI,
            tls=True,
            tlsAllowInvalidCertificates=True  # Solve SSL handshake failures
        )
    return _client


def get_db():
    global _db
    if _db is None:
        _db = get_client()[settings.MONGO_DB_NAME]
    return _db


def get_patients():
    global _patients
    if _patients is None:
        _patients = get_db()[settings.MONGO_PATIENT_COLLECTION]
        load_csv_if_empty(_patients)
    return _patients


def load_csv_if_empty(collection):
    """Auto populate insurance dataset only once."""

    try:
        if collection.count_documents({}) > 0:
            print("✔ Insurance records already exist in MongoDB.")
            return
    except Exception as e:
        print("❌ DB connection failed:", e)
        return

    csv_path = Path(__file__).resolve().parent / "data" / "healthcare_dataset.csv"

    if not csv_path.exists():
        print("🚨 CSV missing at", csv_path)
        return

    print("📌 Importing internal CSV to MongoDB...")

    try:
        with csv_path.open("r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            docs = list(reader)

            if docs:
                collection.insert_many(docs)
                print(f"✔ Imported {len(docs)} patient records.")
            else:
                print("⚠ CSV file empty.")
    except Exception as e:
        print("❌ CSV import failed:", e)
