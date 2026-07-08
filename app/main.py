from tqdm import tqdm
from app.config import settings
from app.gmail import get_gmail_service, get_recent_emails
from app.labels import apply_label, get_or_create_label, archive_email
from app.llm import classify_email
from app.logger import logger
from app.constants import NEEDS_REVIEW_LABEL


def main() -> None:
    service = get_gmail_service()
    emails = get_recent_emails()

    label_id_cache: dict[str, str] = {}
    processed = 0
    archived = 0
    needs_review = 0
    errors = 0

    def get_cached_label_id(label_name: str) -> str:
        if label_name not in label_id_cache:
            label_id_cache[label_name] = get_or_create_label(
                service,
                label_name,
            )

        return label_id_cache[label_name]

    for email in tqdm(
        emails,
        desc="Processing emails",
    ):
        try:
            classification = classify_email(email)

            if classification.confidence < settings.min_confidence:
                label_name = NEEDS_REVIEW_LABEL
                should_archive = False
                action = "Needs Review"
            else:
                label_name = classification.category
                should_archive = settings.enable_archiving

                if should_archive:
                    action = "Applied Label + Archived"
                else:
                    action = "Applied Label"

            if settings.dry_run:
                action = "Dry Run: " + action

            label_id = get_cached_label_id(label_name)

            if not settings.dry_run:
                apply_label(
                    service,
                    email.id,
                    label_id,
                )

                if should_archive:
                    archive_email(
                        service,
                        email.id,
                    )

            logger.info(
                "Email ID=%s | Subject='%s' | Label='%s' | Confidence=%.2f | Action='%s'",
                email.id,
                email.subject,
                label_name,
                classification.confidence,
                action,
            )

            processed += 1

            if label_name == NEEDS_REVIEW_LABEL:
                needs_review += 1

            if should_archive:
                archived += 1

        except Exception:
            logger.exception(
                "Failed processing email ID=%s",
                email.id,
            )

            errors += 1

    print()
    print("=" * 50)
    print("Run complete!  Stats below.")
    print("=" * 50)
    print(f"Processed:     {processed}")
    print(f"Archived:      {archived}")
    print(f"Needs Review:  {needs_review}")
    print(f"Errors:        {errors}")


if __name__ == "__main__":
    main()
