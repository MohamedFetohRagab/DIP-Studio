"""Sharpening with a Butterworth high-pass filter."""
import numpy as np
from .common import clip_uint8, apply_per_channel
from .frequency_filters import build_mask


def butterworth_sharpening(image, cutoff: float = 30.0, order: int = 2, gain: float = 1.0):
    """Sharpened = original + gain * high-pass(original), via FFT."""
    def sharpen(channel):
        spectrum = np.fft.fftshift(np.fft.fft2(channel.astype(np.float64)))
        mask = build_mask(channel.shape, "butterworth", "high", cutoff, order)
        high = np.real(np.fft.ifft2(np.fft.ifftshift(spectrum * mask)))
        return clip_uint8(channel.astype(np.float64) + gain * high)
    return apply_per_channel(image, sharpen)
