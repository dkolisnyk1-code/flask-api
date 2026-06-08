from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hello():
    return jsonify({"message": "Welcome to MusicLib!"})


@app.route("/info")
def info():
    return jsonify({"version": "1.0.0", "author": "d.kolisnyk1"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/changelog")
def changelog():
    return jsonify(
        {
            "app": "MusicLib",
            "latest": "0.1.0",
            "changes": ["Initial release"],
            "author": "d.kolisnyk1",
        }
    )


@app.route("/api/status")
def status():
    return jsonify(
        {
            "status": "ok",
            "service": "MusicLib",
            "version": "1.0.0",
            "author": "d.kolisnyk1",
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
