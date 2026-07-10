import httpx
from openai import OpenAI

from app.config import LLMProvider, settings
from app.models import Classification, Email
from app.prompts import build_classification_prompt, build_email_prompt


# Helper function to select LLM.
def classify_email(email: Email) -> Classification:

    # Use LLM from OpenAI.
    if settings.llm_provider == LLMProvider.OPENAI:
        return classify_with_openai(email)

    # Use local LLM through Ollama.
    elif settings.llm_provider == LLMProvider.OLLAMA:
        return classify_with_local_model(email)

    # Store LLM providers other than OpenAI or Ollama.
    provider_name = (
        settings.llm_provider.value
        if isinstance(settings.llm_provider, LLMProvider)
        else str(settings.llm_provider)
    )

    # Raise an error if LLM provider not OpenAI or Ollama.
    raise ValueError(f"Unknown LLM provider: {provider_name}")


# Use OpenAI LLM to classify email.
def classify_with_openai(email: Email) -> Classification:

    # Attach OpenAI API key.
    client = OpenAI(
        api_key=settings.openai_api_key,
    )

    # Retrieve response using OpenAI API.
    response = client.chat.completions.create(
        model=settings.llm_model,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": build_classification_prompt(),
            },
            {
                "role": "user",
                "content": build_email_prompt(email),
            },
        ],
    )

    # Save formatted response.
    result = response.choices[0].message.content

    return Classification.model_validate_json(result)


# Use local LLM through Ollama to classify email.
def classify_with_local_model(email: Email) -> Classification:

    # Retrieve response using Ollama and local LLM.
    response = httpx.post(
        "http://localhost:11434/api/chat",
        json={
            "model": settings.llm_model,
            "messages": [
                {
                    "role": "system",
                    "content": build_classification_prompt(),
                },
                {
                    "role": "user",
                    "content": build_email_prompt(email),
                },
            ],
            "format": "json",
            "stream": False,
        },
        timeout=120,
    )

    # Prevent request failures.
    response.raise_for_status()

    # Save formatted response.
    content = response.json()["message"]["content"]

    return Classification.model_validate_json(content)
