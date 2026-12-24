import os
import logging
import uuid
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request, g

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger("greengrid")

FACILITIES = [
    {
        "name": "Coimbatore Solar Park",
        "generation": 480,
        "target": 500,
        "status": "Operational"
    },
    {
        "name": "Madurai Solar Park",
        "generation": 210,
        "target": 350,
        "status": "Warning"
    },
    {
        "name": "Tirunelveli Solar Park",
        "generation": 0,
        "target": 400,
        "status": "Offline"
    }
]


def failure_enabled():
    return os.getenv("SIMULATE_FAILURE", "false").lower() == "true"


@app.before_request
def before_request():
    g.request_id = request.headers.get(
        "X-Request-ID", str(uuid.uuid4())
    )
    g.start_time = datetime.now(timezone.utc)


@app.after_request
def after_request(response):
    response.headers["X-Request-ID"] = g.request_id

    elapsed = (
        datetime.now(timezone.utc) - g.start_time
    ).total_seconds()

    logger.info(
        "request_id=%s method=%s path=%s status=%s duration=%.4f",
        g.request_id,
        request.method,
        request.path,
        response.status_code,
        elapsed
    )

    return response


@app.route("/")
def dashboard():
    if failure_enabled():
        logger.error("Controlled application failure")
        return "Application temporarily unavailable", 503

    total_generation = sum(
        facility["generation"] for facility in FACILITIES
    )

    offline_count = sum(
        1 for facility in FACILITIES
        if facility["status"] == "Offline"
    )

    return render_template(
        "index.html",
        facilities=FACILITIES,
        total_generation=total_generation,
        total_facilities=len(FACILITIES),
        offline_count=offline_count,
        app_version=APP_VERSION
    )


@app.route("/health")
def health():
    if failure_enabled():
        logger.error("Health check failed")
        return jsonify({
            "status": "unhealthy",
            "version": APP_VERSION
        }), 503

    return jsonify({
        "status": "healthy",
        "version": APP_VERSION,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200


@app.route("/api/facilities")
def get_facilities():
    if failure_enabled():
        return jsonify({"error": "Service unavailable"}), 503

    return jsonify({
        "facilities": FACILITIES,
        "total_generation": sum(
            f["generation"] for f in FACILITIES
        ),
        "total_facilities": len(FACILITIES)
    }), 200


@app.errorhandler(500)
def internal_error(error):
    logger.exception("Internal application error")
    return jsonify({
        "error": "Internal server error"
    }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
