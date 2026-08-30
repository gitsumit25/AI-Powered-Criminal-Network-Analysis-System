from flask import Flask, send_from_directory
from api.routes import api
from pathlib import Path
import os

app = Flask(__name__)

app.register_blueprint(api)

FRONTEND_FOLDER = Path(__file__).resolve().parent / "frontend"


@app.route("/")
def frontend():
    return send_from_directory(
        str(FRONTEND_FOLDER),
        "index.html"
    )


@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(
        str(FRONTEND_FOLDER),
        filename
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )