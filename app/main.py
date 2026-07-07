from app.gmail_client import get_recent_emails
from app.llm import classify_email


def main() -> None:
    emails = get_recent_emails(limit=5)

    for email in emails:
        classification = classify_email(email)

        print("=" * 50)
        print(f"Subject: {email.subject}")
        print(f"Category: {classification.category}")
        print(f"Confidence: {classification.confidence}")
        print(f"Reason: {classification.reason}")


if __name__ == "__main__":
    main()
