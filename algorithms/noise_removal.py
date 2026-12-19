"""Noise removal filters, implemented manually."""
import numpy as np
from .common import clip_uint8, convolve2d, apply_per_channel


def _windows(channel: np.ndarray, size: int) -> np.ndarray:
    """Collect every size x size neighborhood using stride tricks."""
    pad = size // 2
    padded = np.pad(channel, pad, mode="edge")
    shape = (channel.shape[0], channel.shape[1], size, size)
    strides = padded.strides * 2
    return np.lib.stride_tricks.as_strided(padded, shape=shape, strides=strides)


def median_filter(image: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    """Replace each pixel with the median of its neighborhood.

    Best for salt-and-pepper noise. Written from scratch with NumPy.
    """
    if kernel_size % 2 == 0 or kernel_size < 3:
        raise ValueError("Kernel size must be an odd number >= 3.")
    def median(channel):
        win = _windows(channel, kernel_size)
        return np.median(win.reshape(channel.shape[0], channel.shape[1], -1), axis=2).astype(np.uint8)
    return apply_per_channel(image, median)


def average_filter(image: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    """Replace each pixel with the average of its neighborhood (box filter)."""
    if kernel_size % 2 == 0 or kernel_size < 3:
        raise ValueError("Kernel size must be an odd number >= 3.")
    kernel = np.ones((kernel_size, kernel_size)) / (kernel_size * kernel_size)
    return apply_per_channel(image, lambda ch: clip_uint8(convolve2d(ch, kernel)))
