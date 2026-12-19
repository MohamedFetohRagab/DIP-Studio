"""Frequency-domain filtering with FFT.

Pipeline: FFT -> shift spectrum to center -> multiply by filter mask ->
inverse shift -> inverse FFT -> real part.
"""
import numpy as np
from .common import clip_uint8, apply_per_channel


def _distance_grid(shape):
    rows, cols = shape
    u = np.arange(rows) - rows // 2
    v = np.arange(cols) - cols // 2
    vv, uu = np.meshgrid(v, u)
    return np.sqrt(uu ** 2 + vv ** 2)


def build_mask(shape, kind: str, mode: str, cutoff: float, order: int = 2) -> np.ndarray:
    """Build the filter transfer function H(u, v)."""
    d = _distance_grid(shape)
    if cutoff <= 0:
        raise ValueError("Cutoff frequency must be greater than 0.")
    if kind == "ideal":
        low = (d <= cutoff).astype(np.float64)
    elif kind == "gaussian":
        low = np.exp(-(d ** 2) / (2.0 * cutoff ** 2))
    elif kind == "butterworth":
        low = 1.0 / (1.0 + (d / cutoff) ** (2 * order))
    else:
        raise ValueError(f"Unknown filter kind: {kind}")
    return low if mode == "low" else 1.0 - low


def _filter_channel(channel: np.ndarray, kind, mode, cutoff, order) -> np.ndarray:
    spectrum = np.fft.fftshift(np.fft.fft2(channel.astype(np.float64)))
    mask = build_mask(channel.shape, kind, mode, cutoff, order)
    filtered = np.fft.ifft2(np.fft.ifftshift(spectrum * mask))
    return clip_uint8(np.real(filtered))


def frequency_filter(image, kind="ideal", mode="low", cutoff=30.0, order=2):
    """Apply an ideal / Gaussian / Butterworth low- or high-pass filter."""
    return apply_per_channel(image, lambda ch: _filter_channel(ch, kind, mode, cutoff, order))
