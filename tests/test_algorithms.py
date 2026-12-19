"""Unit tests for the manually implemented algorithms."""
import numpy as np
import pytest
from algorithms.grayscale import rgb_to_grayscale
from algorithms.thresholding import binary_threshold
from algorithms.brightness import adjust_brightness
from algorithms.contrast import contrast_stretching, histogram_equalization
from algorithms.gamma import gamma_correction
from algorithms.noise_removal import median_filter, average_filter
from algorithms.smoothing import gaussian_blur, butterworth_low_pass
from algorithms.edge_detection import sobel_edge_detection, laplacian_edge_detection
from algorithms.sharpening import butterworth_sharpening
from algorithms.frequency_filters import frequency_filter
from algorithms.segmentation import edge_based_segmentation, hole_filling, knn_color_segmentation
from algorithms.noise import salt_and_pepper_noise, gaussian_noise

RGB = np.random.default_rng(0).integers(0, 256, (40, 40, 3), dtype=np.uint8)
GRAY = np.random.default_rng(1).integers(0, 256, (40, 40), dtype=np.uint8)


def check(result, shape):
    assert result.shape == shape
    assert result.dtype == np.uint8
    assert result.min() >= 0 and result.max() <= 255


def test_grayscale_formula():
    img = np.array([[[255, 0, 0]]], dtype=np.uint8)
    assert rgb_to_grayscale(img)[0, 0] == round(0.299 * 255)
    check(rgb_to_grayscale(RGB), (40, 40))


def test_threshold():
    result = binary_threshold(GRAY, 128)
    assert set(np.unique(result)) <= {0, 255}


def test_brightness_clips():
    assert adjust_brightness(np.array([[250]], np.uint8), 30)[0, 0] == 255
    assert adjust_brightness(np.array([[10]], np.uint8), -30)[0, 0] == 0


def test_contrast_and_equalization():
    check(contrast_stretching(RGB), RGB.shape)
    check(histogram_equalization(RGB), (40, 40))


def test_gamma():
    dark = np.full((10, 10), 64, np.uint8)
    assert gamma_correction(dark, 0.5).mean() > 64   # brightens
    assert gamma_correction(dark, 2.0).mean() < 64   # darkens
    with pytest.raises(ValueError):
        gamma_correction(dark, 0)


def test_median_removes_salt_and_pepper():
    clean = np.full((30, 30), 120, np.uint8)
    noisy = salt_and_pepper_noise(clean, 0.2)
    cleaned = median_filter(noisy, 3)
    assert np.abs(cleaned.astype(int) - 120).mean() < np.abs(noisy.astype(int) - 120).mean()


def test_average_and_gaussian_blur():
    check(average_filter(RGB, 3), RGB.shape)
    check(gaussian_blur(GRAY, 5, 1.0), GRAY.shape)
    check(butterworth_low_pass(GRAY, 20, 2), GRAY.shape)


def test_edge_detection():
    img = np.zeros((40, 40), np.uint8); img[:, 20:] = 255
    assert sobel_edge_detection(img)[:, 19:21].max() > 200
    check(laplacian_edge_detection(img), img.shape)


def test_frequency_filters_and_sharpening():
    for kind in ("ideal", "gaussian", "butterworth"):
        for mode in ("low", "high"):
            check(frequency_filter(GRAY, kind, mode, 15, 2), GRAY.shape)
    check(butterworth_sharpening(RGB, 20, 2), RGB.shape)


def test_segmentation():
    check(edge_based_segmentation(RGB, 80), (40, 40))
    ring = np.zeros((40, 40), np.uint8); ring[10:30, 10:30] = 255; ring[16:24, 16:24] = 0
    filled = hole_filling(ring, 128)
    assert filled[20, 20] == 255  # the hole is filled
    check(knn_color_segmentation(RGB, k=3), RGB.shape)


def test_noise_generators():
    check(salt_and_pepper_noise(GRAY, 0.1), GRAY.shape)
    check(gaussian_noise(RGB, 20), RGB.shape)
