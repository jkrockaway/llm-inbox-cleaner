from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


#
class Settings(BaseSettings):
    #
    llm_provider: str = Field(
        default="local",
        alias="LLM_PROVIDER",
    )

    #
    llm_model: str = Field(
        default="llama3.1:8b",
        alias="LLM_MODEL",
    )

    #
    openai_api_key: str = Field(alias="OPENAI_API_KEY")

    #
    dry_run: bool = Field(
        default=False,
        alias="DRY_RUN",
    )

    #
    enable_archiving: bool = Field(
        default=False,
        alias="ENABLE_ARCHIVING",
    )

    #
    min_confidence: float = Field(
        default=0.80,
        alias="MIN_CONFIDENCE",
    )

    #
    gmail_query: str = Field(
        default="in:inbox",
        alias="GMAIL_QUERY",
    )

    #
    email_limit: int = Field(
        default=10,
        alias="EMAIL_LIMIT",
    )

    #
    model_config = SettingsConfigDict(
        env_file=".env",
        populate_by_name=True,
    )


#
settings = Settings()


#
def apply_cli_overrides(
    dry_run: bool = False,
    provider: str | None = None,
    model: str | None = None,
    confidence: int | None = None,
    limit: int | None = None,
    archive: bool = False,
) -> None:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    if dry_run:
        settings.dry_run = True

    #
    if provider:
        settings.llm_provider = provider

    #
    if model:
        settings.llm_model = model

    #
    if confidence is not None:
        settings.min_confidence = confidence

    #
    if limit is not None:
        settings.email_limit = limit

    #
    if archive:
        settings.enable_archiving = True
