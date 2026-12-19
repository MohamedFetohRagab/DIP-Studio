"""RGB to grayscale conversion."""
import numpy as np
from .common import clip_uint8


def rgb_to_grayscale(image: np.ndarray) -> np.ndarray:
    """Gray = 0.299R + 0.587G + 0.114B (luminosity method)."""
    if image.ndim == 2:
        return image.copy()
    r, g, b = image[:, :, 0], image[:, :, 1], image[:, :, 2]
    return clip_uint8(0.299 * r + 0.587 * g + 0.114 * b)
