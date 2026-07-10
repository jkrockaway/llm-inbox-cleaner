from app.config import load_labels
from app.models import Email


# Create text to prompt LLM on classification task.
def build_classification_prompt() -> str:

    # Unpack categories into string.
    categories = "\n".join(
        [f"- {label}: {description}" for label, description in load_labels().items()]
    )

    # Specify categories and output type within prompt.
    return (
        "You classify emails into exactly one category.\n\n"
        "Available categories:\n"
        f"{categories}\n\n"
        "Choose the single best category. "
        "Return JSON with exactly these fields: "
        "category, confidence, reason."
    )


# Unpack email for LLM prompting.
def build_email_prompt(email: Email) -> str:

    return f"Sender: {email.sender}\nSubject: {email.subject}\nBody: {email.body}"
