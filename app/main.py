import os
import time
from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

REQUEST_COUNT = Counter("http_requests_total", "Total HTTP requests", ["method", "endpoint", "status"])
REQUEST_LATENCY = Histogram("http_request_duration_seconds", "HTTP request latency")


def create_app():
    app = Flask(__name__)
    app.config["APP_VERSION"] = os.getenv("APP_VERSION", "1.0.0")
    app.config["ENVIRONMENT"] = os.getenv("APP_ENV", "development")

    @app.before_request
    def start_timer():
        from flask import g
        g.request_start_time = time.perf_counter()

    @app.after_request
    def record_metrics(response):
        from flask import request, g
        elapsed = time.perf_counter() - getattr(g, "request_start_time", time.perf_counter())
        REQUEST_COUNT.labels(request.method, request.endpoint or "unknown", response.status_code).inc()
        REQUEST_LATENCY.observe(elapsed)
        return response

    @app.get("/")
    def home():
        return jsonify({
            "project": "End-to-End DevOps Automation Platform",
            "message": "Flask app deployed with Docker, CI/CD and Kubernetes",
            "version": app.config["APP_VERSION"],
            "environment": app.config["ENVIRONMENT"],
            "status": "running",
        })

    @app.get("/health")
    def health():
        return jsonify({"status": "healthy"}), 200

    @app.get("/ready")
    def ready():
        return jsonify({"status": "ready"}), 200

    @app.get("/metrics")
    def metrics():
        return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

    @app.errorhandler(404)
    def not_found(_error):
        return jsonify({"error": "not found"}), 404

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
