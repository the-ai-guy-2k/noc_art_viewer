from io import BytesIO
from pathlib import Path

from main import app
from werkzeug.datastructures import FileStorage


def _post_zip(client, zip_path: Path):
    with zip_path.open("rb") as handle:
        return client.post(
            "/",
            data={"artifact_zip": (handle, zip_path.name)},
            content_type="multipart/form-data",
        )


def test_get_index_returns_dashboard_shell():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "N.O.C. Art Viewer" in body


def test_post_valid_zip_returns_dashboard_content(sample_zip_path):
    client = app.test_client()
    response = _post_zip(client, sample_zip_path)

    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "N.O.C. Art Viewer" in body
    assert "Artifact Filename" in body
    assert "Operational Sections" in body
    assert sample_zip_path.name in body


def test_post_missing_file_shows_error():
    client = app.test_client()
    response = client.post("/", data={}, content_type="multipart/form-data")

    assert response.status_code == 200
    assert "Please choose a .zip file." in response.get_data(as_text=True)


def test_post_invalid_extension_shows_error():
    client = app.test_client()
    upload = FileStorage(stream=BytesIO(b"not a zip"), filename="artifact.txt")
    response = client.post(
        "/",
        data={"artifact_zip": upload},
        content_type="multipart/form-data",
    )

    assert response.status_code == 200
    assert "Only .zip uploads are supported." in response.get_data(as_text=True)
