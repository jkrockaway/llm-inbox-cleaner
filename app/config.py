import json
from enum import Enum
from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# Supported LLM providers.
class LLMProvider(str, Enum):
    OPENAI = "openai"
    OLLAMA = "ollama"


# Load configuration settings.
class Settings(BaseSettings):
    dry_run: bool = Field(
        default=False,
        alias="DRY_RUN",
    )

    enable_archiving: bool = Field(
        default=False,
        alias="ENABLE_ARCHIVING",
    )

    labels_file: str = Field(default="labels.json", alias="LABELS_FILE")

    review_label: str = Field(default="NEEDS REVIEW", alias="REVIEW_LABEL")

    llm_provider: LLMProvider = Field(
        default=LLMProvider.OPENAI,
        alias="LLM_PROVIDER",
    )

    llm_model: str = Field(
        default="gpt-4o-mini",
        alias="LLM_MODEL",
    )

    openai_api_key: str | None = Field(
        default=None,
        alias="OPENAI_API_KEY",
    )

    min_confidence: float = Field(
        default=0.75,
        alias="MIN_CONFIDENCE",
    )

    max_characters: int = Field(
        default=2000,
        alias="MAX_CHARACTERS",
    )

    gmail_query: str = Field(
        default="in:inbox",
        alias="GMAIL_QUERY",
    )

    email_limit: int = Field(
        default=10,
        alias="EMAIL_LIMIT",
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        populate_by_name=True,
    )


# Create settings object from environment.
settings = Settings()


# Override environment with command line settings.
def apply_cli_overrides(
    dry_run: bool = False,
    archive: bool = False,
    provider: LLMProvider | None = None,
    model: str | None = None,
    confidence: float | None = None,
    limit: int | None = None,
) -> None:

    if dry_run:
        settings.dry_run = True

    if archive:
        settings.enable_archiving = True

    if provider is not None:
        settings.llm_provider = provider

    if model is not None:
        settings.llm_model = model

    if confidence is not None:
        settings.min_confidence = confidence

    if limit is not None:
        settings.email_limit = limit


# Convert JSON label-description file into dictionary.
def load_labels() -> dict[str, str]:

    # Decode JSON labels file.
    with Path(settings.labels_file).open(encoding="utf-8") as file:
        labels = json.load(file)

    # Raise error for non-JSON labels file.
    if not isinstance(labels, dict):
        raise ValueError("Label configuration must be a JSON object.")

    return {str(label): str(description) for label, description in labels.items()}


# Convert label-description dictionary to label list.
def get_label_names() -> list[str]:
    return list(load_labels().keys())
