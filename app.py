"""Digital Image Processing Studio - Flask backend entry point."""
from flask import Flask, jsonify
from config import MAX_CONTENT_LENGTH, PORT
from routes.image_routes import image_bp

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH
app.register_blueprint(image_bp)


@app.after_request
def add_cors_headers(response):
    """Allow the React dev server to call this API."""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.errorhandler(413)
def too_large(_error):
    return jsonify({"error": "Image is too large. Maximum size is 10 MB."}), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=PORT, debug=True)
