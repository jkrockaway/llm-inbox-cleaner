from app.constants import LABELS
from app.models import Email


#
def build_classification_prompt() -> str:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    categories = "\n".join(
        [f"- {label}: {description}" for label, description in LABELS.items()]
    )

    #
    return (
        "You classify emails into exactly one category.\n\n"
        "Available categories:\n"
        f"{categories}\n\n"
        "Choose the single best category. "
        "Return JSON with exactly these fields: "
        "category, confidence, reason."
    )


#
def build_email_prompt(email: Email) -> str:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    return f"Sender: {email.sender}\nSubject: {email.subject}\nBody: {email.body}"
