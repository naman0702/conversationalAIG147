from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Optional


class DataServiceError(Exception):
    """Base exception for report/reference data errors."""


class ReportNotFoundError(DataServiceError):
    """Raised when the requested report ID does not exist."""


class TestNotFoundError(DataServiceError):
    """Raised when a requested test is not present in a report."""


class ReferenceRangeNotFoundError(DataServiceError):
    """Raised when a test has no matching reference-range entry."""


class InvalidDatasetError(DataServiceError):
    """Raised when a JSON dataset is missing required structure."""


def _normalise(value: str) -> str:
    """Normalise names/IDs for case-insensitive, punctuation-tolerant matching."""
    return re.sub(r"[^a-z0-9]+", "", str(value).strip().lower())


def _default_data_path(filename: str) -> Path:
 
    project_root = Path(__file__).resolve().parent.parent
    candidates = [
        project_root / "data" / filename,
        project_root / filename,
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    # Return the recommended path so the resulting error is actionable.
    return candidates[0]
def _load_json(path: str | Path) -> dict[str, Any]:
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(
            f"Dataset file not found: {file_path}. "
            "Check the path or place the JSON file in the data/ folder."
        )

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as exc:
        raise InvalidDatasetError(
            f"Invalid JSON in {file_path} at line {exc.lineno}, "
            f"column {exc.colno}: {exc.msg}"
        ) from exc

    if not isinstance(data, dict):
        raise InvalidDatasetError(f"{file_path} must contain a JSON object.")
    return data
