from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    openai_api_key: str
    dry_run: bool = True

    class Config:
        env_file = ".env"


settings = Settings()
