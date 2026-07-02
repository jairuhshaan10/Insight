from typing import Dict

from utils.sanitiser import sanitise_input


EXIT_COMMANDS = {"exit", "quit", "q"}


def prompt_required(label: str) -> str:
    while True:
        raw_value = input(f"{label}: ")

        if raw_value.strip().lower() in EXIT_COMMANDS:
            raise KeyboardInterrupt

        cleaned = sanitise_input(raw_value)

        if cleaned:
            return cleaned

        print(f"{label} cannot be empty. Please enter a valid value.")


def collect_business_case() -> Dict[str, str]:
    return {
        "company_name": prompt_required("Company name"),
        "industry": prompt_required("Industry"),
        "business_goal": prompt_required("Business goal or problem"),
    }