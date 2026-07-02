import os

from crewai import LLM

from config.settings import get_settings


def build_llm() -> LLM:
    settings = get_settings()

    if settings.llm_provider == "ollama":
        return LLM(
            model=f"ollama/{settings.ollama_model}",
            base_url=settings.ollama_base_url,
        )

    if settings.llm_provider == "openai":
        if not os.getenv("OPENAI_API_KEY"):
            raise RuntimeError("OPENAI_API_KEY is missing from environment.")
        return LLM(model=settings.openai_model)

    raise RuntimeError(f"Unsupported LLM_PROVIDER: {settings.llm_provider}")