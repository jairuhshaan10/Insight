import re
from pathlib import Path


def ensure_directory(path: str | Path) -> Path:
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def safe_filename(value: str) -> str:
    cleaned = value.lower().strip()
    cleaned = re.sub(r"[^a-z0-9_-]+", "_", cleaned)
    cleaned = cleaned.strip("_")

    return cleaned or "report"