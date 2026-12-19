"""Image loading / saving with Pillow (I/O only, no processing)."""
import base64
import io
import numpy as np
from PIL import Image


def load_image(file) -> tuple[np.ndarray, dict]:
    """Load an uploaded file into a NumPy array plus metadata."""
    img = Image.open(file.stream)
    img.load()
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    array = np.array(img)
    meta = {"width": img.width, "height": img.height, "mode": img.mode}
    return array, meta


def image_to_base64(array: np.ndarray) -> str:
    """Encode a NumPy image array as a base64 PNG string."""
    img = Image.fromarray(array)
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")
