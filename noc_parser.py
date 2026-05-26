from __future__ import annotations

from pathlib import Path, PurePosixPath
from zipfile import ZipFile


EXPECTED_FILES = [
    "README.md",
    "dictionary.md",
    "current_state.md",
    "active_loops.md",
    "passdown.md",
    "latest_closeout.md",
    "guidance_updates.md",
    "guidance_audit.md",
    "artifact_manifest.md",
    "known_issues.md",
    "future_work.md",
    "unresolved_loops.md",
    "parking_lot.md",
    "guidance/nag_guidance.md",
    "guidance/aci_guidance.md",
    "guidance/nba_guidance.md",
    "guidance/pba_guidance.md",
    "continuity/passdown.md",
    "continuity/continuity_state.md",
    "validation/golden_prompts.md",
    "validation/validation_results.md",
    "telemetry/telemetry.md",
    "telemetry/aiw_success_reports.md",
    "telemetry/aiw_error_reports.md",
    "restoration/restoration_log.md",
    "restoration/rollback_log.md",
    "session_closeouts/latest_closeout.md",
]


def _normalize(path_value: str) -> str:
    return str(PurePosixPath(path_value)).strip("./").lower()


def _find_match(all_files: list[str], expected: str) -> str | None:
    expected_norm = _normalize(expected)

    if "/" in expected_norm:
        for file_path in all_files:
            if _normalize(file_path).endswith(expected_norm):
                return file_path
        return None

    for file_path in all_files:
        if PurePosixPath(_normalize(file_path)).name == expected_norm:
            return file_path
    return None


def _read_zip_text(zip_file: ZipFile, file_path: str) -> str:
    with zip_file.open(file_path) as file_handle:
        return file_handle.read().decode("utf-8", errors="replace")


def parse_noc_artifact(zip_path):
    source_path = str(Path(zip_path))

    with ZipFile(source_path, "r") as artifact_zip:
        all_files = [
            name for name in artifact_zip.namelist() if not name.endswith("/")
        ]

        found_expected_files = []
        missing_expected_files = []

        for expected in EXPECTED_FILES:
            matched = _find_match(all_files, expected)
            if matched:
                found_expected_files.append(expected)
            else:
                missing_expected_files.append(expected)

        def section_content(candidates: list[str]) -> str:
            for candidate in candidates:
                matched = _find_match(all_files, candidate)
                if matched:
                    return _read_zip_text(artifact_zip, matched)
            return "Not found"

        sections = {
            "current_state": section_content(["current_state.md"]),
            "active_loops": section_content(["active_loops.md"]),
            "latest_closeout": section_content(
                ["latest_closeout.md", "session_closeouts/latest_closeout.md"]
            ),
            "passdown": section_content(["passdown.md", "continuity/passdown.md"]),
            "known_issues": section_content(["known_issues.md"]),
            "future_work": section_content(["future_work.md"]),
        }

        guidance_targets = [
            "guidance/nag_guidance.md",
            "guidance/aci_guidance.md",
            "guidance/nba_guidance.md",
            "guidance/pba_guidance.md",
            "guidance_updates.md",
            "guidance_audit.md",
        ]
        guidance_files_found = [
            item for item in guidance_targets if _find_match(all_files, item)
        ]

    return {
        "filename": Path(source_path).name,
        "total_files": len(all_files),
        "found_expected_files": found_expected_files,
        "missing_expected_files": missing_expected_files,
        "sections": sections,
        "guidance_files_found": guidance_files_found,
        "all_files": sorted(all_files),
    }
