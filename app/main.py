from app.config import settings
from app.gmail_client import get_gmail_service, get_recent_emails
from app.labels import apply_label, get_or_create_label
from app.llm import classify_email


def main() -> None:
    service = get_gmail_service()
    emails = get_recent_emails()

    for email in emails:
        classification = classify_email(email)

        print("=" * 50)
        print(f"Subject: {email.subject}")
        print(f"Category: {classification.category}")
        print(f"Confidence: {classification.confidence}")
        print(f"Reason: {classification.reason}")

        if settings.dry_run:
            print(f"DRY RUN: Would apply label '{classification.category}'")
            continue

        label_id = get_or_create_label(
            service,
            classification.category,
        )

        apply_label(
            service,
            email.id,
            label_id,
        )

        print(f"Applied label: {classification.category}")


if __name__ == "__main__":
    main()
