import logging
from pathlib import Path

from config.settings import get_settings
from utils.file_utils import ensure_directory


def configure_logging() -> None:
    settings = get_settings()
    log_dir = ensure_directory(settings.log_directory)
    log_file = Path(log_dir) / "app.log"

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)