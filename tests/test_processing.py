import pytest
from app.config import settings
from app.constants import NEEDS_REVIEW_LABEL
from app.models import Classification
from app.processing import determine_processing_decision, format_action


#
def test_low_confidence_email_goes_to_needs_review(monkeypatch):
    monkeypatch.setattr(settings, "min_confidence", 0.80)
    monkeypatch.setattr(settings, "enable_archiving", True)

    classification = Classification(
        category="Finance",
        confidence=0.50,
        reason="Low confidence classification",
    )

    decision = determine_processing_decision(classification)

    assert decision.label_name == NEEDS_REVIEW_LABEL
    assert decision.should_archive is False
    assert decision.action == "Low confidence so needs review"


#
def test_high_confidence_email_is_archived_when_archiving_enabled(monkeypatch):
    monkeypatch.setattr(settings, "min_confidence", 0.80)
    monkeypatch.setattr(settings, "enable_archiving", True)

    classification = Classification(
        category="Finance",
        confidence=0.95,
        reason="Bank statement email",
    )

    decision = determine_processing_decision(classification)

    assert decision.label_name == "Finance"
    assert decision.should_archive is True
    assert decision.action == "Applied label and archived"


#
def test_high_confidence_email_is_not_archived_when_archiving_disabled(monkeypatch):
    monkeypatch.setattr(settings, "min_confidence", 0.80)
    monkeypatch.setattr(settings, "enable_archiving", False)

    classification = Classification(
        category="Personal",
        confidence=0.95,
        reason="Message from a friend",
    )

    decision = determine_processing_decision(classification)

    assert decision.label_name == "Personal"
    assert decision.should_archive is False
    assert decision.action == "Applied label"


#
def test_format_action_prefixes_dry_run_when_enabled(monkeypatch):
    monkeypatch.setattr(settings, "dry_run", True)

    assert format_action("Applied label") == "Applied label (DRY RUN)"


#
def test_format_action_does_not_change_action_when_dry_run_disabled(monkeypatch):
    monkeypatch.setattr(settings, "dry_run", False)

    assert format_action("Applied label") == "Applied label"


#
@pytest.mark.parametrize(
    ("confidence", "expected_label", "expected_should_archive", "expected_action"),
    [
        (0.89, NEEDS_REVIEW_LABEL, False, "Low confidence so needs review"),
        (0.90, "Finance", True, "Applied label and archived"),
        (0.91, "Finance", True, "Applied label and archived"),
    ],
)
def test_processing_decision_confidence_threshold_boundary(
    monkeypatch,
    confidence,
    expected_label,
    expected_should_archive,
    expected_action,
):
    monkeypatch.setattr(settings, "min_confidence", 0.90)
    monkeypatch.setattr(settings, "enable_archiving", True)

    classification = Classification(
        category="Finance",
        confidence=confidence,
        reason="Boundary test",
    )

    decision = determine_processing_decision(classification)

    assert decision.label_name == expected_label
    assert decision.should_archive is expected_should_archive
    assert decision.action == expected_action
