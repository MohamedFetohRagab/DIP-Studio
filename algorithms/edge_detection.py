"""Edge detection: Sobel and Laplacian operators."""
import numpy as np
from .common import clip_uint8, convolve2d
from .grayscale import rgb_to_grayscale

SOBEL_X = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float64)
SOBEL_Y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.float64)
LAPLACIAN = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]], dtype=np.float64)


def sobel_edge_detection(image: np.ndarray) -> np.ndarray:
    """Gradient magnitude sqrt(Gx^2 + Gy^2) with Sobel kernels."""
    gray = rgb_to_grayscale(image)
    gx = convolve2d(gray, SOBEL_X)
    gy = convolve2d(gray, SOBEL_Y)
    return clip_uint8(np.sqrt(gx ** 2 + gy ** 2))


def laplacian_edge_detection(image: np.ndarray) -> np.ndarray:
    """Second-derivative response with the Laplacian kernel."""
    gray = rgb_to_grayscale(image)
    return clip_uint8(np.abs(convolve2d(gray, LAPLACIAN)))
