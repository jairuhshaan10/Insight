import pytest
from pydantic import ValidationError

from models.business_case import BusinessCase


def test_valid_business_case():
    case = BusinessCase(
        company_name="BrightBrew Coffee",
        industry="Specialty coffee retail",
        business_goal="Improve customer retention",
    )

    assert case.company_name == "BrightBrew Coffee"
    assert case.industry == "Specialty coffee retail"
    assert case.business_goal == "Improve customer retention"


def test_empty_company_name_rejected():
    with pytest.raises(ValidationError):
        BusinessCase(
            company_name="",
            industry="Retail",
            business_goal="Grow revenue",
        )


def test_whitespace_industry_rejected():
    with pytest.raises(ValidationError):
        BusinessCase(
            company_name="Acme",
            industry="    ",
            business_goal="Grow revenue",
        )


def test_empty_business_goal_rejected():
    with pytest.raises(ValidationError):
        BusinessCase(
            company_name="Acme",
            industry="Retail",
            business_goal="",
        )


def test_prompt_context_contains_all_fields():
    case = BusinessCase(
        company_name="Acme",
        industry="Retail",
        business_goal="Reduce stockouts",
    )

    context = case.to_prompt_context()

    assert "Acme" in context
    assert "Retail" in context
    assert "Reduce stockouts" in context