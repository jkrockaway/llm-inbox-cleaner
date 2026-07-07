from dotenv import load_dotenv
from openai import OpenAI
from app.models import Classification, Email


load_dotenv()

client = OpenAI()


def classify_email(email: Email) -> Classification:
    """Classify an email using an LLM."""

    response = client.chat.completions.create(
        model="gpt-5-mini",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": (
                    "You classify emails into categories. "
                    "Return JSON with exactly these fields: "
                    "category, confidence, reason."
                ),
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
