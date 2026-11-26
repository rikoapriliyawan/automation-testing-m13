"""Membaca konfigurasi dari environment variable / file .env."""
import os
from dotenv import load_dotenv

load_dotenv()  # membaca file .env bila ada (di CI nilai berasal dari secrets)


def _bool(value, default=False):
    if value is None:
        return default
    return str(value).strip().lower() in ("1", "true", "yes", "y")


BASE_URL = os.getenv("BASE_URL", "http://localhost:8000/login.html")
TEST_USER = os.getenv("TEST_USER", "")
TEST_PASS = os.getenv("TEST_PASS", "")
BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = _bool(os.getenv("HEADLESS"), False)
TIMEOUT = int(os.getenv("TIMEOUT", "10"))
