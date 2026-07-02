from unittest.mock import patch

import pytest

from services.validation_service import collect_business_case, prompt_required


def test_prompt_required_accepts_valid_input():
    with patch("builtins.input", return_value="Acme Corp"):
        assert prompt_required("Company name") == "Acme Corp"


def test_prompt_required_retries_empty_then_accepts_valid_input():
    with patch("builtins.input", side_effect=["   ", "Retail"]):
        assert prompt_required("Industry") == "Retail"


def test_prompt_required_exits_on_exit_command():
    with patch("builtins.input", return_value="exit"):
        with pytest.raises(KeyboardInterrupt):
            prompt_required("Company name")


def test_collect_business_case():
    with patch(
        "builtins.input",
        side_effect=[
            "BrightBrew Coffee",
            "Specialty coffee retail",
            "Improve customer retention",
        ],
    ):
        result = collect_business_case()

    assert result == {
        "company_name": "BrightBrew Coffee",
        "industry": "Specialty coffee retail",
        "business_goal": "Improve customer retention",
    }