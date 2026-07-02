import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    llm_provider: str
    ollama_model: str
    ollama_base_url: str
    openai_model: str
    max_input_length: int
    report_directory: str
    log_directory: str


def get_settings() -> Settings:
    return Settings(
        llm_provider=os.getenv("LLM_PROVIDER", "ollama").strip().lower(),
        ollama_model=os.getenv("OLLAMA_MODEL", "llama3.1").strip(),
        ollama_base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").strip(),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip(),
        max_input_length=int(os.getenv("MAX_INPUT_LENGTH", "500")),
        report_directory=os.getenv("REPORT_DIRECTORY", "reports").strip(),
        log_directory=os.getenv("LOG_DIRECTORY", "logs").strip(),
    )