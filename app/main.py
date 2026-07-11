from tqdm import tqdm

from app.config import settings
from app.display import print_run_configuration, print_run_statistics
from app.gmail import get_gmail_service, get_recent_emails
from app.labels import apply_label, archive_email, LabelManager
from app.llm import classify_email
from app.logger import logger
from app.models import ProcessingStats
from app.processing import determine_processing_decision, format_action


# Run email labeling workflow.
def run_labeler() -> None:

    # Display run configuration.
    print_run_configuration()

    # Connect to Gmail and query emails.
    service = get_gmail_service()
    emails = get_recent_emails(service)

    # Display whether dry run or live run in command line.
    if settings.dry_run:
        logger.info("Starting application in DRY RUN mode.")
    else:
        logger.info("Starting application in LIVE mode.")

    # Initialize label cache and run statistics.
    label_cache = LabelManager(service)
    stats = ProcessingStats()

    # Process emails while displaying progress in command line.
    for email in tqdm(emails, desc="Processing", ncols=75, unit="email"):
        try:
            # Classify email using selected LLM.
            classification = classify_email(email)

            # Convert classification into inbox decisions.
            decision = determine_processing_decision(
                classification,
            )

            # Fetch label ID, creating and caching if necessary.
            label_id = label_cache.get_label_id(
                decision.label_name,
            )

            # Only modify Gmail during a live run.
            if not settings.dry_run:
                apply_label(
                    service,
                    email.id,
                    label_id,
                )

                # Archive when relevant to processing decision.
                if decision.should_archive:
                    archive_email(
                        service,
                        email.id,
                    )

            # Print dry-run results to command line.
            else:
                print()
                print()
                print(
                    f"Subject= {email.subject} | Label={decision.label_name} | Confidence={classification.confidence}"
                )
                print()

            # Record classification result and processing action.
            logger.info(
                "Subject='%s' | Label='%s' | Confidence=%.2f | Action='%s'",
                email.subject,
                decision.label_name,
                classification.confidence,
                format_action(decision.action),
            )

            # Update run statistics using decision.
            stats.record(decision)

        # Record failure and continue processing.
        except Exception:
            logger.exception(
                "Failed processing email ID=%s",
                email.id,
            )

            stats.errors += 1

    # Record aggregate run statistics.
    logger.info(
        "Run complete | Mode=%s | Processed=%s | Archived=%s | Needs Review=%s | Errors=%s",
        "DRY RUN" if settings.dry_run else "LIVE",
        stats.processed,
        stats.archived,
        stats.needs_review,
        stats.errors,
    )

    # Print aggregate run statistics to command line.
    print_run_statistics(
        stats.processed,
        stats.archived,
        stats.needs_review,
        stats.errors,
    )


# Run the application when executed.
def main() -> None:
    run_labeler()


if __name__ == "__main__":
    main()
