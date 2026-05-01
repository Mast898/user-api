from flask import Flask, jsonify
import os

app = Flask(__name__)

APP_ENV = os.getenv("APP_ENV", "deployment")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/app/users")
def users():
    return jsonify({
        "env":APP_ENV,
        "version": APP_VERSION,
        "users": [
            {"id": 1, "name": "Alise"},
            {"id": 2, "name": "Bob"}
        ]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

    