from app.config import settings
from app.gmail_client import get_gmail_service, get_recent_emails
from app.labels import apply_label, get_or_create_label, archive_email
from app.llm import classify_email
from app.constants import NEEDS_REVIEW_LABEL


def main() -> None:

    label_id_cache: dict[str, str] = {}
    service = get_gmail_service()
    emails = get_recent_emails()

    def get_cached_label_id(label_name: str) -> str:
        if label_name not in label_id_cache:
            label_id_cache[label_name] = get_or_create_label(
                service,
                label_name,
            )

        return label_id_cache[label_name]

    for email in emails:
        classification = classify_email(email)

        print("=" * 50)
        print(f"Subject: {email.subject}")
        print(f"Category: {classification.category}")
        print(f"Confidence: {classification.confidence}")
        print(f"Reason: {classification.reason}")

        if classification.confidence < settings.min_confidence:
            review_label_id = get_cached_label_id(
                NEEDS_REVIEW_LABEL,
            )

            if settings.dry_run:
                print(f"DRY RUN: Would apply label '{NEEDS_REVIEW_LABEL}'")
            else:
                apply_label(
                    service,
                    email.id,
                    review_label_id,
                )

                print(f"Applied label: {NEEDS_REVIEW_LABEL}")

            continue

        category_label_id = get_cached_label_id(
            classification.category,
        )

        if settings.dry_run:
            print(f"DRY RUN: Would apply label '{classification.category}'")
        else:
            apply_label(
                service,
                email.id,
                category_label_id,
            )

            print(f"Applied label: {classification.category}")

        if settings.enable_archiving:
            if settings.dry_run:
                print("DRY RUN: Would archive email")

            else:
                archive_email(
                    service,
                    email.id,
                )

                print("Archived email")


if __name__ == "__main__":
    main()
