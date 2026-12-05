import os

from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "dev")


@app.get("/")
def home():
    return jsonify(message="Hello from the CI/CD pipeline", version=VERSION)


@app.get("/health")
def health():
    return jsonify(status="ok"), 200
