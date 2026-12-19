"""Application configuration."""
import os

MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 MB upload limit
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}
PORT = int(os.environ.get("PORT", 5000))
