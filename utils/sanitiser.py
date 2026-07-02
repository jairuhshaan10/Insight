import re

from config.settings import get_settings


def sanitise_input(value: str) -> str:
    settings = get_settings()

    if value is None:
        return ""

    cleaned = str(value).strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    cleaned = re.sub(r"[<>`{}]", "", cleaned)
    cleaned = cleaned.replace("\x00", "")

    return cleaned[: settings.max_input_length]