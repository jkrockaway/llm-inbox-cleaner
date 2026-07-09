import pytest
from pydantic import ValidationError
from app.constants import NEEDS_REVIEW_LABEL, get_label_names
from app.models import Classification, ProcessingDecision, ProcessingStats


#
def test_classification_accepts_valid_category():
    classification = Classification(
        category="Orders & Receipts",
        confidence=0.91,
        reason="Purchase confirmation",
    )

    assert classification.category == "Orders & Receipts"
    assert classification.confidence == 0.91
    assert classification.reason == "Purchase confirmation"


#
def test_classification_rejects_invalid_category():
    with pytest.raises(ValidationError, match="Unknown category"):
        Classification(
            category="Receipts",
            confidence=0.91,
            reason="Purchase confirmation",
        )


#
def test_processing_stats_record_counts_archived_decision():
    stats = ProcessingStats()
    decision = ProcessingDecision(
        label_name="Finance",
        should_archive=True,
        action="Applied Label + Archived",
    )

    stats.record(decision)

    assert stats.processed == 1
    assert stats.archived == 1
    assert stats.needs_review == 0
    assert stats.errors == 0


#
def test_processing_stats_record_counts_needs_review_decision():
    stats = ProcessingStats()
    decision = ProcessingDecision(
        label_name=NEEDS_REVIEW_LABEL,
        should_archive=False,
        action="Needs Review",
    )

    stats.record(decision)

    assert stats.processed == 1
    assert stats.archived == 0
    assert stats.needs_review == 1
    assert stats.errors == 0


#
@pytest.mark.parametrize("category", get_label_names())
def test_classification_accepts_each_configured_category(category):
    classification = Classification(
        category=category,
        confidence=0.95,
        reason="Valid category from configured labels",
    )

    assert classification.category == category
