from datetime import datetime
from pathlib import Path

from config.settings import get_settings
from utils.file_utils import ensure_directory, safe_filename


def save_report(company_name: str, report: str) -> Path:
    settings = get_settings()
    report_dir = ensure_directory(settings.report_directory)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{safe_filename(company_name)}_ai_consultancy_report_{timestamp}.md"

    report_path = Path(report_dir) / filename
    report_path.write_text(report, encoding="utf-8")

    return report_path


def display_report(report: str) -> None:
    print("\n" + "=" * 80)
    print("FINAL AI CONSULTANCY REPORT")
    print("=" * 80)
    print(report)
    print("=" * 80)