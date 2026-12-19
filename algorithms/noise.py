"""Noise generators for experimentation (bonus feature)."""
import numpy as np
from .common import clip_uint8


def salt_and_pepper_noise(image: np.ndarray, amount: float = 0.05) -> np.ndarray:
    """Randomly set a fraction of pixels to white (salt) or black (pepper)."""
    noisy = image.copy()
    rng = np.random.default_rng()
    mask = rng.random(image.shape[:2])
    noisy[mask < amount / 2] = 0
    noisy[mask > 1 - amount / 2] = 255
    return noisy


def gaussian_noise(image: np.ndarray, sigma: float = 25.0) -> np.ndarray:
    """Add zero-mean Gaussian noise with the given standard deviation."""
    rng = np.random.default_rng()
    noise = rng.normal(0, sigma, image.shape)
    return clip_uint8(image.astype(np.float64) + noise)
