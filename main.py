from flask import Flask, send_from_directory
from api.routes import api
from pathlib import Path
import os

FRONTEND_FOLDER = Path(__file__).resolve().parent / "frontend"

app = Flask(
    __name__,
    static_folder=str(FRONTEND_FOLDER),
    static_url_path=""
)

app.register_blueprint(api)


@app.route("/")
def frontend():
    return send_from_directory(
        str(FRONTEND_FOLDER),
        "index.html"
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )