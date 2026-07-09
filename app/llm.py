import httpx
from openai import OpenAI
from app.prompts import build_classification_prompt, build_email_prompt
from app.config import settings
from app.models import Classification, Email


#
def classify_email(email: Email) -> Classification:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    if settings.llm_provider == "openai":
        return classify_with_openai(email)

    #
    if settings.llm_provider == "local":
        return classify_with_local_model(email)

    #
    raise ValueError(f"Unknown LLM provider: {settings.llm_provider}")


#
def classify_with_openai(email: Email) -> Classification:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    client = OpenAI(
        api_key=settings.openai_api_key,
    )

    #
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

    #
    result = response.choices[0].message.content

    return Classification.model_validate_json(result)


#
def classify_with_local_model(email: Email) -> Classification:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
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

    #
    response.raise_for_status()

    #
    content = response.json()["message"]["content"]

    return Classification.model_validate_json(content)
