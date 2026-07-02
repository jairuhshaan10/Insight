from pydantic import BaseModel, Field, field_validator

from config.settings import get_settings
from utils.sanitiser import sanitise_input


settings = get_settings()


class BusinessCase(BaseModel):
    company_name: str = Field(min_length=1, max_length=settings.max_input_length)
    industry: str = Field(min_length=1, max_length=settings.max_input_length)
    business_goal: str = Field(min_length=1, max_length=settings.max_input_length)

    @field_validator("company_name", "industry", "business_goal")
    @classmethod
    def validate_clean_text(cls, value: str) -> str:
        cleaned = sanitise_input(value)

        if not cleaned:
            raise ValueError("Input cannot be empty.")

        return cleaned

    def to_prompt_context(self) -> str:
        return (
            f"Company Name: {self.company_name}\n"
            f"Industry: {self.industry}\n"
            f"Business Goal or Problem: {self.business_goal}\n"
        )