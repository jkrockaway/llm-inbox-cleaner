import pytest
from app.config import settings
from app.constants import NEEDS_REVIEW_LABEL
from app.models import Classification
from app.processing import determine_processing_decision, format_action


def test_high_confidence_archives_email(monkeypatch):

    monkeypatch.setattr(
        settings,
        "min_confidence",
        0.80,
    )

    monkeypatch.setattr(
        settings,
        "enable_archiving",
        True,
    )

    classification = Classification(
        category="Orders & Receipts",
        confidence=0.95,
        reason="Purchase confirmation",
    )

    decision = determine_processing_decision(
        classification,
    )

    assert decision.label_name == "Orders & Receipts"
    assert decision.should_archive is True
    assert decision.action == "Applied Label + Archived"
