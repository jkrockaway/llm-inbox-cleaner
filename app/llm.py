from dotenv import load_dotenv
from openai import OpenAI
from app.constants import LABELS
from app.models import Classification, Email


load_dotenv()

client = OpenAI()


def build_classification_prompt() -> str:
    """Build the category instructions dynamically."""

    categories = "\n".join(
        [f"- {label}: {description}" for label, description in LABELS.items()]
    )

    return (
        "You classify emails into exactly one category.\n\n"
        "Available categories:\n"
        f"{categories}\n\n"
        "Choose the single best category. "
        "Return JSON with exactly these fields: "
        "category, confidence, reason."
    )


def classify_email(email: Email) -> Classification:
    """Classify an email using an LLM."""

    response = client.chat.completions.create(
        model="gpt-5-mini",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": build_classification_prompt(),
            },
            {
                "role": "user",
                "content": (
                    f"Sender: {email.sender}\n"
                    f"Subject: {email.subject}\n"
                    f"Body: {email.body}"
                ),
            },
        ],
    )

    result = response.choices[0].message.content

    return Classification.model_validate_json(result)
