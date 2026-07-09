from tqdm import tqdm
from app.cli import parse_args
from app.config import settings, apply_cli_overrides
from app.display import print_run_configuration, print_run_statistics
from app.gmail import get_gmail_service, get_recent_emails
from app.labels import LabelManager, apply_label, archive_email
from app.llm import classify_email
from app.logger import logger
from app.models import ProcessingStats
from app.processing import determine_processing_decision, format_action


#
def main() -> None:

    #
    args = parse_args()
    apply_cli_overrides(args)
    print_run_configuration()

    #
    service = get_gmail_service()
    emails = get_recent_emails()

    #
    if settings.dry_run:
        logger.info("Starting application in DRY RUN mode.  No changes will be made.")
    else:
        logger.info("Starting application in LIVE mode.")

    #
    label_cache = LabelManager(service)
    stats = ProcessingStats()

    #
    for email in tqdm(emails, desc="Processing", ncols=75, unit="email"):
        try:
            #
            classification = classify_email(email)

            #
            decision = determine_processing_decision(
                classification,
            )

            #
            label_id = label_cache.get_label_id(
                decision.label_name,
            )

            #
            if not settings.dry_run:
                apply_label(
                    service,
                    email.id,
                    label_id,
                )

                #
                if decision.should_archive:
                    archive_email(
                        service,
                        email.id,
                    )

            #
            logger.info(
                "Email ID=%s | Subject='%s' | Label='%s' | Confidence=%.2f | Action='%s'",
                email.id,
                email.subject,
                decision.label_name,
                classification.confidence,
                format_action(decision.action),
            )

            #
            stats.record(decision)

        #
        except Exception:
            logger.exception(
                "Failed processing email ID=%s",
                email.id,
            )

            #
            stats.errors += 1

    #
    logger.info(
        "Run complete | Mode=%s | Processed=%s | Archived=%s | Needs Review=%s | Errors=%s",
        "DRY RUN" if settings.dry_run else "LIVE",
        stats.processed,
        stats.archived,
        stats.needs_review,
        stats.errors,
    )

    #
    print_run_statistics(
        stats.processed,
        stats.archived,
        stats.needs_review,
        stats.errors,
    )


#
if __name__ == "__main__":
    main()
