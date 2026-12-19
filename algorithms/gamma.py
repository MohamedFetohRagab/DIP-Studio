"""Gamma correction."""
import numpy as np
from .common import clip_uint8


def gamma_correction(image: np.ndarray, gamma: float = 0.6) -> np.ndarray:
    """s = 255 * (r / 255) ** gamma. gamma < 1 brightens, gamma > 1 darkens."""
    if gamma <= 0:
        raise ValueError("Gamma must be greater than 0.")
    normalized = image.astype(np.float64) / 255.0
    return clip_uint8(255.0 * np.power(normalized, gamma))
