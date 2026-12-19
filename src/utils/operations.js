// User-facing operations. The user picks a result, the backend picks the algorithm.
export const CATEGORIES = [
  {
    name: "Basic Adjustments",
    operations: [
      { id: "grayscale", label: "Convert to Grayscale", params: [] },
      { id: "black_white", label: "Black & White", params: [{ key: "threshold", label: "Threshold", min: 0, max: 255, step: 1, value: 128 }] },
      { id: "brightness", label: "Brightness", params: [{ key: "bias", label: "Brightness bias", min: -100, max: 100, step: 1, value: 30 }] },
      { id: "gamma", label: "Fix Dark / Bright Image (Gamma)", params: [{ key: "gamma", label: "Gamma", min: 0.2, max: 3, step: 0.1, value: 0.6 }] },
    ],
  },
  {
    name: "Image Enhancement",
    operations: [
      { id: "contrast_stretch", label: "Enhance Contrast (Stretching)", params: [] },
      { id: "histogram_equalization", label: "Enhance Contrast (Histogram Equalization)", params: [] },
      { id: "sharpen", label: "Sharpen Image", params: [
        { key: "cutoff", label: "Cutoff frequency", min: 5, max: 100, step: 1, value: 30 },
        { key: "order", label: "Butterworth order", min: 1, max: 5, step: 1, value: 2 },
      ] },
    ],
  },
  {
    name: "Noise Removal",
    operations: [
      { id: "remove_noise_median", label: "Remove Noise (Median)", params: [{ key: "kernel_size", label: "Filter size", options: [3, 5, 7], value: 3 }] },
      { id: "remove_noise_average", label: "Remove Noise (Average)", params: [{ key: "kernel_size", label: "Filter size", options: [3, 5, 7], value: 3 }] },
    ],
  },
  {
    name: "Smoothing & Blurring",
    operations: [
      { id: "blur_average", label: "Blur (Average)", params: [{ key: "kernel_size", label: "Filter size", options: [3, 5, 7, 9], value: 5 }] },
      { id: "blur_gaussian", label: "Blur (Gaussian)", params: [
        { key: "kernel_size", label: "Filter size", options: [3, 5, 7, 9], value: 5 },
        { key: "sigma", label: "Sigma", min: 0.5, max: 3, step: 0.1, value: 1 },
      ] },
      { id: "blur_butterworth", label: "Blur (Butterworth Low-Pass)", params: [
        { key: "cutoff", label: "Cutoff frequency", min: 5, max: 100, step: 1, value: 30 },
        { key: "order", label: "Butterworth order", min: 1, max: 5, step: 1, value: 2 },
      ] },
    ],
  },
  {
    name: "Edge Detection",
    operations: [
      { id: "edges_sobel", label: "Detect Edges (Sobel)", params: [] },
      { id: "edges_laplacian", label: "Detect Edges (Laplacian)", params: [] },
    ],
  },
  {
    name: "Frequency-Domain Filters",
    operations: [
      { id: "freq_ideal_low", label: "Ideal Low-Pass", params: [{ key: "cutoff", label: "Cutoff frequency", min: 5, max: 100, step: 1, value: 30 }] },
      { id: "freq_gaussian_low", label: "Gaussian Low-Pass", params: [{ key: "cutoff", label: "Cutoff frequency", min: 5, max: 100, step: 1, value: 30 }] },
      { id: "freq_ideal_high", label: "Ideal High-Pass", params: [{ key: "cutoff", label: "Cutoff frequency", min: 5, max: 100, step: 1, value: 30 }] },
      { id: "freq_gaussian_high", label: "Gaussian High-Pass", params: [{ key: "cutoff", label: "Cutoff frequency", min: 5, max: 100, step: 1, value: 30 }] },
    ],
  },
  {
    name: "Segmentation",
    operations: [
      { id: "segment_edges", label: "Edge-Based Segmentation", params: [{ key: "threshold", label: "Edge threshold", min: 10, max: 200, step: 1, value: 80 }] },
      { id: "segment_holes", label: "Fill Holes", params: [{ key: "threshold", label: "Threshold", min: 0, max: 255, step: 1, value: 128 }] },
      { id: "segment_knn", label: "Color Segmentation (KNN)", params: [{ key: "k", label: "Number of colors (K)", min: 2, max: 8, step: 1, value: 4 }] },
    ],
  },
  {
    name: "Add Noise (Experiment)",
    operations: [
      { id: "noise_salt_pepper", label: "Add Salt-and-Pepper Noise", params: [{ key: "amount", label: "Noise amount", min: 0.01, max: 0.3, step: 0.01, value: 0.05 }] },
      { id: "noise_gaussian", label: "Add Gaussian Noise", params: [{ key: "sigma", label: "Noise strength (sigma)", min: 5, max: 60, step: 1, value: 25 }] },
    ],
  },
];

export const ALL_OPERATIONS = CATEGORIES.flatMap((c) => c.operations);
