"""Brightness adjustment."""
import numpy as np
from .common import clip_uint8


def adjust_brightness(image: np.ndarray, bias: int = 30) -> np.ndarray:
    """Add a constant bias to every pixel, clipped to 0-255."""
    return clip_uint8(image.astype(np.float64) + bias)
