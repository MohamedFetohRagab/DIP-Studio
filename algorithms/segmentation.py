"""Image segmentation: edge-based, hole filling, KNN color segmentation."""
from collections import deque
import numpy as np
from .edge_detection import sobel_edge_detection
from .thresholding import binary_threshold


def edge_based_segmentation(image: np.ndarray, threshold: int = 80) -> np.ndarray:
    """Segment by edges: Sobel magnitude above the threshold marks boundaries."""
    edges = sobel_edge_detection(image)
    return np.where(edges > threshold, 255, 0).astype(np.uint8)


def hole_filling(image: np.ndarray, threshold: int = 128) -> np.ndarray:
    """Fill holes inside foreground objects.

    Flood-fill the background from the image border; any background pixel
    the flood cannot reach is a hole and becomes foreground.
    """
    binary = binary_threshold(image, threshold) > 0
    rows, cols = binary.shape
    visited = np.zeros_like(binary)
    queue = deque()
    for r in range(rows):
        for c in (0, cols - 1):
            if not binary[r, c] and not visited[r, c]:
                visited[r, c] = True; queue.append((r, c))
    for c in range(cols):
        for r in (0, rows - 1):
            if not binary[r, c] and not visited[r, c]:
                visited[r, c] = True; queue.append((r, c))
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr, nc] and not binary[nr, nc]:
                visited[nr, nc] = True; queue.append((nr, nc))
    filled = binary | ~visited
    return np.where(filled, 255, 0).astype(np.uint8)


def knn_color_segmentation(image: np.ndarray, k: int = 4, iterations: int = 12) -> np.ndarray:
    """Segment colors into k groups.

    Each pixel is assigned to its nearest color center (nearest-neighbor
    assignment in RGB space), centers are recomputed as group means, and
    the process repeats until the centers settle. Implemented manually.
    """
    if image.ndim == 2:
        image = np.stack([image] * 3, axis=2)
    pixels = image.reshape(-1, 3).astype(np.float64)
    rng = np.random.default_rng(42)
    centers = pixels[rng.choice(len(pixels), size=k, replace=False)]
    labels = np.zeros(len(pixels), dtype=int)
    for _ in range(iterations):
        distances = np.linalg.norm(pixels[:, None, :] - centers[None, :, :], axis=2)
        labels = np.argmin(distances, axis=1)
        new_centers = np.array([
            pixels[labels == i].mean(axis=0) if np.any(labels == i) else centers[i]
            for i in range(k)
        ])
        if np.allclose(new_centers, centers):
            break
        centers = new_centers
    segmented = centers[labels].reshape(image.shape)
    return np.clip(np.rint(segmented), 0, 255).astype(np.uint8)
