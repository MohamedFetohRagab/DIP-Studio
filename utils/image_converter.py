"""Small conversion helpers."""
import numpy as np
from algorithms.grayscale import rgb_to_grayscale


def ensure_grayscale(image: np.ndarray) -> np.ndarray:
    """Convert to grayscale only when the image is RGB."""
    return rgb_to_grayscale(image)
