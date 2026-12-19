"""Binary thresholding (black & white)."""
import numpy as np
from .grayscale import rgb_to_grayscale


def binary_threshold(image: np.ndarray, threshold: int = 128) -> np.ndarray:
    """Pixels above T become white (255), the rest black (0)."""
    gray = rgb_to_grayscale(image)
    return np.where(gray > threshold, 255, 0).astype(np.uint8)
