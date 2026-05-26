from pathlib import Path

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from noc_parser import parse_noc_artifact


BASE_DIR = Path(__file__).resolve().parent
UPLOADS_DIR = BASE_DIR / "uploads"
ALLOWED_EXTENSIONS = {".zip"}

UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 200 * 1024 * 1024


def _allowed_file(filename: str) -> bool:
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error_message = None

    if request.method == "POST":
        uploaded_file = request.files.get("artifact_zip")
        if not uploaded_file or not uploaded_file.filename:
            error_message = "Please choose a .zip file."
        elif not _allowed_file(uploaded_file.filename):
            error_message = "Only .zip uploads are supported."
        else:
            safe_name = secure_filename(uploaded_file.filename)
            destination = UPLOADS_DIR / safe_name
            uploaded_file.save(destination)

            try:
                result = parse_noc_artifact(destination)
            except Exception as exc:
                error_message = f"Unable to parse artifact: {exc}"

    return render_template("index.html", result=result, error_message=error_message)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
