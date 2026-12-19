"""Contrast enhancement: stretching and histogram equalization."""
import numpy as np
from .common import clip_uint8, apply_per_channel
from .grayscale import rgb_to_grayscale


def contrast_stretching(image: np.ndarray) -> np.ndarray:
    """Stretch the intensity range [min, max] to the full [0, 255]."""
    def stretch(channel):
        lo, hi = float(channel.min()), float(channel.max())
        if hi == lo:
            return channel.copy()
        return clip_uint8((channel.astype(np.float64) - lo) * 255.0 / (hi - lo))
    return apply_per_channel(image, stretch)


def histogram_equalization(image: np.ndarray) -> np.ndarray:
    """Equalize the histogram using its cumulative distribution function."""
    gray = rgb_to_grayscale(image)
    hist = np.bincount(gray.ravel(), minlength=256).astype(np.float64)
    cdf = np.cumsum(hist)
    cdf_min = cdf[cdf > 0].min()
    lut = clip_uint8((cdf - cdf_min) / (gray.size - cdf_min) * 255.0)
    return lut[gray]
