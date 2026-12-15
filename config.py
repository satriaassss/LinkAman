"""Configuration aplikasi LinkAman."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = os.environ.get("LINKAMAN_SECRET_KEY", "development-only-change-me")
    DATABASE_PATH = os.environ.get("LINKAMAN_DATABASE", str(BASE_DIR / "database" / "linkaman.db"))
    MODEL_DIR = Path(os.environ.get("LINKAMAN_MODEL_DIR", str(BASE_DIR / "models" / "flask_bundle")))
    MAX_CONTENT_LENGTH = 16 * 1024
    JSON_SORT_KEYS = False
