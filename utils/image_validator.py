"""Upload validation."""
from config import ALLOWED_EXTENSIONS


def validate_upload(file) -> str:
    """Return an error message, or an empty string when the file is valid."""
    if file is None or file.filename == "":
        return "No image file was uploaded."
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        return "Only JPG, JPEG and PNG images are supported."
    return ""
