"""REST API routes for image processing."""
import json
import time
from flask import Blueprint, jsonify, request
from services.image_service import process_image
from utils.image_loader import load_image, image_to_base64
from utils.image_validator import validate_upload

image_bp = Blueprint("image", __name__)


@image_bp.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "Digital Image Processing Studio"})


@image_bp.post("/api/image/process")
def process():
    file = request.files.get("image")
    error = validate_upload(file)
    if error:
        return jsonify({"error": error}), 400
    operation = request.form.get("operation", "")
    try:
        params = json.loads(request.form.get("params", "{}"))
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid parameters format."}), 400
    try:
        array, meta = load_image(file)
        start = time.perf_counter()
        result, algorithm = process_image(array, operation, params)
        duration_ms = round((time.perf_counter() - start) * 1000, 1)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception:
        return jsonify({"error": "Could not process this image. Please try another file."}), 500
    return jsonify({
        "image": image_to_base64(result),
        "operation": operation,
        "algorithm": algorithm,
        "duration_ms": duration_ms,
        "original": meta,
        "result": {
            "width": int(result.shape[1]),
            "height": int(result.shape[0]),
            "mode": "RGB" if result.ndim == 3 else "L",
        },
    })


@image_bp.post("/api/image/noise")
def add_noise():
    """Bonus endpoint: add noise so removal filters can be demonstrated."""
    request.form = request.form.copy()
    kind = request.form.get("kind", "salt_pepper")
    operation = "noise_salt_pepper" if kind == "salt_pepper" else "noise_gaussian"
    file = request.files.get("image")
    error = validate_upload(file)
    if error:
        return jsonify({"error": error}), 400
    try:
        params = json.loads(request.form.get("params", "{}"))
        array, meta = load_image(file)
        result, algorithm = process_image(array, operation, params)
    except (ValueError, json.JSONDecodeError) as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify({"image": image_to_base64(result), "algorithm": algorithm, "original": meta})
