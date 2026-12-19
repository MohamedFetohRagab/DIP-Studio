"""Shared helpers: manual convolution and range handling (NumPy only)."""
import numpy as np


def clip_uint8(image: np.ndarray) -> np.ndarray:
    """Clip values to the valid 0-255 range and convert to uint8."""
    return np.clip(np.rint(image), 0, 255).astype(np.uint8)


def convolve2d(image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    """Manual 2D convolution for a grayscale image.

    The image is padded by edge replication so border pixels are handled,
    then each kernel tap is applied with vectorized NumPy slicing.
    This is our own implementation - no library filtering function is used.
    """
    img = image.astype(np.float64)
    k = np.flip(kernel.astype(np.float64))  # convolution flips the kernel
    kh, kw = k.shape
    ph, pw = kh // 2, kw // 2
    padded = np.pad(img, ((ph, ph), (pw, pw)), mode="edge")
    out = np.zeros_like(img)
    for i in range(kh):
        for j in range(kw):
            out += k[i, j] * padded[i:i + img.shape[0], j:j + img.shape[1]]
    return out


def apply_per_channel(image: np.ndarray, fn) -> np.ndarray:
    """Apply a grayscale function to an RGB image channel by channel."""
    if image.ndim == 2:
        return fn(image)
    return np.stack([fn(image[:, :, c]) for c in range(image.shape[2])], axis=2)
