from dotenv import load_dotenv
from openai import OpenAI
from app.models import Classification, Email
from app.constants import LABELS, get_label_names

load_dotenv()

client = OpenAI()

label_descriptions = "\n".join(
    [f"{label}: {LABELS[label]}" for label in get_label_names()]
)

system_prompt = (
    "You classify emails into exactly one category.\n\n"
    "Available categories:\n"
    f"{label_descriptions}\n\n"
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
                "content": system_prompt,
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
