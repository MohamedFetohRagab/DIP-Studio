"""Maps user-facing operations to algorithm implementations.

The user picks a result ("Remove Noise"); this service picks the algorithm.
"""
import numpy as np
from algorithms import (
    grayscale, thresholding, brightness, contrast, gamma,
    noise_removal, smoothing, edge_detection, sharpening,
    frequency_filters, segmentation, noise,
)


def _p(params, key, default):
    value = params.get(key, default)
    return default if value is None else value


OPERATIONS = {
    "grayscale": ("Weighted grayscale conversion", lambda img, p: grayscale.rgb_to_grayscale(img)),
    "black_white": ("Binary thresholding", lambda img, p: thresholding.binary_threshold(img, int(_p(p, "threshold", 128)))),
    "brightness": ("Brightness bias", lambda img, p: brightness.adjust_brightness(img, int(_p(p, "bias", 30)))),
    "contrast_stretch": ("Contrast stretching", lambda img, p: contrast.contrast_stretching(img)),
    "histogram_equalization": ("Histogram equalization", lambda img, p: contrast.histogram_equalization(img)),
    "gamma": ("Gamma correction", lambda img, p: gamma.gamma_correction(img, float(_p(p, "gamma", 0.6)))),
    "remove_noise_median": ("Median filter", lambda img, p: noise_removal.median_filter(img, int(_p(p, "kernel_size", 3)))),
    "remove_noise_average": ("Average filter", lambda img, p: noise_removal.average_filter(img, int(_p(p, "kernel_size", 3)))),
    "blur_average": ("Average filter", lambda img, p: noise_removal.average_filter(img, int(_p(p, "kernel_size", 5)))),
    "blur_gaussian": ("Gaussian low-pass (spatial)", lambda img, p: smoothing.gaussian_blur(img, int(_p(p, "kernel_size", 5)), float(_p(p, "sigma", 1.0)))),
    "blur_butterworth": ("Butterworth low-pass (FFT)", lambda img, p: smoothing.butterworth_low_pass(img, float(_p(p, "cutoff", 30)), int(_p(p, "order", 2)))),
    "edges_sobel": ("Sobel operator", lambda img, p: edge_detection.sobel_edge_detection(img)),
    "edges_laplacian": ("Laplacian operator", lambda img, p: edge_detection.laplacian_edge_detection(img)),
    "sharpen": ("Butterworth high-pass sharpening", lambda img, p: sharpening.butterworth_sharpening(img, float(_p(p, "cutoff", 30)), int(_p(p, "order", 2)))),
    "freq_ideal_low": ("Ideal low-pass (FFT)", lambda img, p: frequency_filters.frequency_filter(img, "ideal", "low", float(_p(p, "cutoff", 30)))),
    "freq_gaussian_low": ("Gaussian low-pass (FFT)", lambda img, p: frequency_filters.frequency_filter(img, "gaussian", "low", float(_p(p, "cutoff", 30)))),
    "freq_ideal_high": ("Ideal high-pass (FFT)", lambda img, p: frequency_filters.frequency_filter(img, "ideal", "high", float(_p(p, "cutoff", 30)))),
    "freq_gaussian_high": ("Gaussian high-pass (FFT)", lambda img, p: frequency_filters.frequency_filter(img, "gaussian", "high", float(_p(p, "cutoff", 30)))),
    "segment_edges": ("Edge-based segmentation", lambda img, p: segmentation.edge_based_segmentation(img, int(_p(p, "threshold", 80)))),
    "segment_holes": ("Hole filling", lambda img, p: segmentation.hole_filling(img, int(_p(p, "threshold", 128)))),
    "segment_knn": ("KNN color segmentation", lambda img, p: segmentation.knn_color_segmentation(img, int(_p(p, "k", 4)))),
    "noise_salt_pepper": ("Salt-and-pepper noise", lambda img, p: noise.salt_and_pepper_noise(img, float(_p(p, "amount", 0.05)))),
    "noise_gaussian": ("Gaussian noise", lambda img, p: noise.gaussian_noise(img, float(_p(p, "sigma", 25)))),
}


def process_image(image: np.ndarray, operation: str, params: dict) -> tuple[np.ndarray, str]:
    """Run one operation and return (result, algorithm name)."""
    if operation not in OPERATIONS:
        raise ValueError(f"Unknown operation: {operation}")
    algorithm_name, fn = OPERATIONS[operation]
    return fn(image, params or {}), algorithm_name
