from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.models import LLMProvider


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

    llm_provider: LLMProvider = Field(
        default=LLMProvider.OLLAMA,
        alias="LLM_PROVIDER",
    )

    llm_model: str = Field(
        default="llama3.1:8b",
        alias="LLM_MODEL",
    )

    openai_api_key: str = Field(alias="OPENAI_API_KEY")

    min_confidence: float = Field(
        default=0.80,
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
    characters: int | None = None,
    query: str | None = None,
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

    if characters is not None:
        settings.max_characters = characters

    if query is not None:
        settings.gmail_query = query

    if limit is not None:
        settings.email_limit = limit
