from app.config import settings
from app.constants import NEEDS_REVIEW_LABEL
from app.models import Classification, ProcessingDecision


#
def determine_processing_decision(
    classification: Classification,
) -> ProcessingDecision:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    if classification.confidence < settings.min_confidence:
        return ProcessingDecision(
            label_name=NEEDS_REVIEW_LABEL,
            should_archive=False,
            action="Needs Review",
        )

    #
    if settings.enable_archiving:
        return ProcessingDecision(
            label_name=classification.category,
            should_archive=True,
            action="Applied Label + Archived",
        )

    #
    return ProcessingDecision(
        label_name=classification.category,
        should_archive=False,
        action="Applied Label",
    )


#
def format_action(action: str) -> str:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    if settings.dry_run:
        return f"Dry Run: {action}"

    return action
