from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_ZIP = (
    PROJECT_ROOT
    / "sample_noc_artifacts"
    / "2026-05-26_000400_clooney_noc_art_finance_aiq_convergence_v1.zip"
)

@pytest.fixture
def sample_zip_path():
    if not SAMPLE_ZIP.is_file():
        pytest.skip(f"Sample artifact not found: {SAMPLE_ZIP}")
    return SAMPLE_ZIP
