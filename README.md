# DIP Studio

DIP Studio is a Digital Image Processing web application. The user uploads an image, chooses an operation, adjusts its parameters, and sees the original and processed images side by side.

The project is split into two branches:

- `frontend` — the React and Vite user interface.
- `backend` — the Flask API and the image-processing algorithms.

## Filters and operations

- **Basic adjustments:** grayscale conversion, black-and-white thresholding, brightness, and gamma correction.
- **Enhancement:** contrast stretching, histogram equalization, and sharpening.
- **Noise removal:** median and average filters.
- **Smoothing:** average, Gaussian, and Butterworth low-pass blur.
- **Edge detection:** Sobel and Laplacian operators.
- **Frequency-domain filters:** ideal and Gaussian low-pass and high-pass filters using FFT.
- **Segmentation:** edge-based segmentation, hole filling, and color segmentation.
- **Noise experiments:** salt-and-pepper and Gaussian noise generation.

All algorithms are implemented manually with Python and NumPy. No ready-made OpenCV filter functions are used.
