from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    llm_provider: str = Field(
        default="openai",
        alias="LLM_PROVIDER",
    )

    llm_model: str = Field(
        default="gpt-5-mini",
        alias="LLM_MODEL",
    )

    openai_api_key: str = Field(alias="OPENAI_API_KEY")

    dry_run: bool = Field(
        default=True,
        alias="DRY_RUN",
    )

    enable_archiving: bool = Field(
        default=False,
        alias="ENABLE_ARCHIVING",
    )

    min_confidence: float = Field(
        default=0.80,
        alias="MIN_CONFIDENCE",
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


settings = Settings()
