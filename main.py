from flask import Flask, send_from_directory
from api.routes import api
from pathlib import Path
import os

app = Flask(__name__)

app.register_blueprint(api)

FRONTEND_FOLDER = Path(__file__).resolve().parent / "frontend"


@app.route("/")
def frontend():
    # Find index.html regardless of capitalization
    for file in FRONTEND_FOLDER.iterdir():
        if file.name.lower() == "index.html":
            return send_from_directory(
                str(FRONTEND_FOLDER),
                file.name
            )

    return "index.html not found in frontend folder", 404


@app.route("/<path:filename>")
def frontend_files(filename):
    # Find frontend files without case sensitivity
    requested = filename.lower()

    for file in FRONTEND_FOLDER.iterdir():
        if file.name.lower() == requested:
            return send_from_directory(
                str(FRONTEND_FOLDER),
                file.name
            )

    return "File not found", 404


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )