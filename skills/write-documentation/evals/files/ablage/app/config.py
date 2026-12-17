"""Settings, all from environment variables."""
import os

PORT = int(os.environ.get("ABLAGE_PORT", "8080"))
DATA_DIR = os.environ.get("ABLAGE_DATA_DIR", "/data")
SHARE_MAX_DAYS = int(os.environ.get("ABLAGE_SHARE_MAX_DAYS", "30"))
MAX_UPLOAD_MB = int(os.environ.get("ABLAGE_MAX_UPLOAD_MB", "200"))
SESSION_MINUTES = int(os.environ.get("ABLAGE_SESSION_MINUTES", "60"))
LOCK_AFTER = 5
LOCK_MINUTES = 15
