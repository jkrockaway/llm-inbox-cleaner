from dotenv import load_dotenv
from openai import OpenAI
from app.models import Email


load_dotenv()

client = OpenAI()


def classify_email(email: Email) -> str:
    """Classify an email using an LLM."""

    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You classify emails into one category. "
                    "Return only the category name."
                ),
            },
            {
                "role": "user",
                "content": (f"Sender: {email.sender}\nSubject: {email.subject}\n"),
            },
        ],
    )

    return response.choices[0].message.content.strip()
