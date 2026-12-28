from flask import Blueprint, jsonify, request
from config import MAX_CHARS
from models import scan
from services.detector import analyze

api = Blueprint("api", __name__, url_prefix="/api")

@api.post("/scan")
def check():
    data = request.get_json(silent=True)
    text = data.get("text") if isinstance(data, dict) else None
    if not isinstance(text, str) or not text.strip() or len(text) > MAX_CHARS:
        return jsonify(error=f"Enter between 1 and {MAX_CHARS} characters."), 400
    result = analyze(text)
    scan.save(text, result)
    return jsonify(result)

@api.get("/history")
def history():
    return jsonify(scan.recent())

@api.delete("/history")
def clear_history():
    if not request.is_json:
        return jsonify(error="JSON request required."), 415
    scan.clear()
    return jsonify(ok=True)

@api.get("/stats")
def stats():
    return jsonify(scan.stats())
