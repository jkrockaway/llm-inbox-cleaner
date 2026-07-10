from app.config import settings
from app.constants import NEEDS_REVIEW_LABEL
from app.models import Classification, ProcessingDecision


# Convert email classification into inbox processing decision.
def determine_processing_decision(
    classification: Classification,
) -> ProcessingDecision:

    # Label low-confidence classifications as needing review.
    if classification.confidence < settings.min_confidence:
        return ProcessingDecision(
            label_name=NEEDS_REVIEW_LABEL,
            should_archive=False,
            action="Low confidence so needs review",
        )

    # Label and archive emails with archiving enabled.
    if settings.enable_archiving:
        return ProcessingDecision(
            label_name=classification.category,
            should_archive=True,
            action="Applied label and archived",
        )

    # Only label emails when archiving is disabled.
    return ProcessingDecision(
        label_name=classification.category,
        should_archive=False,
        action="Applied label",
    )


# Reformat action descriptions during dry run.
def format_action(action: str) -> str:

    if settings.dry_run:
        return f"{action} (DRY RUN)"

    return action
