import zipfile
from pathlib import Path

import pytest

from noc_parser import parse_noc_artifact

REQUIRED_RESULT_KEYS = {
    "filename",
    "total_files",
    "found_expected_files",
    "missing_expected_files",
    "sections",
    "guidance_files_found",
    "all_files",
}

REQUIRED_SECTION_KEYS = {
    "current_state",
    "active_loops",
    "latest_closeout",
    "passdown",
    "known_issues",
    "future_work",
}


def test_parse_sample_zip_returns_required_structure(sample_zip_path):
    result = parse_noc_artifact(sample_zip_path)

    assert REQUIRED_RESULT_KEYS <= set(result.keys())
    assert REQUIRED_SECTION_KEYS <= set(result["sections"].keys())
    assert result["filename"] == sample_zip_path.name
    assert result["total_files"] > 0
    assert isinstance(result["all_files"], list)
    assert len(result["all_files"]) == result["total_files"]


def test_parse_sample_zip_finds_readme(sample_zip_path):
    result = parse_noc_artifact(sample_zip_path)

    assert "README.md" in result["found_expected_files"]


def test_parser_finds_operational_files_when_present(tmp_path):
    zip_path = tmp_path / "operational_fixture.zip"
    with zipfile.ZipFile(zip_path, "w") as artifact:
        artifact.writestr("README.md", "# readme")
        artifact.writestr("current_state.md", "state content")
        artifact.writestr("active_loops.md", "loops content")

    result = parse_noc_artifact(zip_path)

    assert "README.md" in result["found_expected_files"]
    assert "current_state.md" in result["found_expected_files"]
    assert "active_loops.md" in result["found_expected_files"]
    assert result["sections"]["current_state"] == "state content"
    assert result["sections"]["active_loops"] == "loops content"


def test_parser_handles_missing_expected_files_safely(tmp_path):
    zip_path = tmp_path / "minimal_fixture.zip"
    with zipfile.ZipFile(zip_path, "w") as artifact:
        artifact.writestr("notes.txt", "no expected files here")

    result = parse_noc_artifact(zip_path)

    assert result["missing_expected_files"]
    assert result["found_expected_files"] == []
    for section_name in REQUIRED_SECTION_KEYS:
        assert result["sections"][section_name] == "Not found"
