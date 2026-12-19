"""Blur and smoothing."""
import numpy as np
from .common import clip_uint8, convolve2d, apply_per_channel
from .frequency_filters import frequency_filter


def gaussian_kernel(size: int, sigma: float) -> np.ndarray:
    """Build a 2D Gaussian kernel: G(x,y) = exp(-(x^2+y^2) / (2 sigma^2))."""
    ax = np.arange(size) - size // 2
    xx, yy = np.meshgrid(ax, ax)
    kernel = np.exp(-(xx ** 2 + yy ** 2) / (2.0 * sigma ** 2))
    return kernel / kernel.sum()


def gaussian_blur(image: np.ndarray, kernel_size: int = 5, sigma: float = 1.0) -> np.ndarray:
    """Spatial Gaussian low-pass smoothing with our own kernel + convolution."""
    kernel = gaussian_kernel(kernel_size, sigma)
    return apply_per_channel(image, lambda ch: clip_uint8(convolve2d(ch, kernel)))


def butterworth_low_pass(image: np.ndarray, cutoff: float = 30.0, order: int = 2) -> np.ndarray:
    """Butterworth low-pass filtering in the frequency domain (FFT)."""
    return frequency_filter(image, kind="butterworth", mode="low", cutoff=cutoff, order=order)
