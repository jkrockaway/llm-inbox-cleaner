from dataclasses import dataclass
from pydantic import BaseModel, field_validator
from app.constants import get_label_names, NEEDS_REVIEW_LABEL


#
class Email(BaseModel):
    id: str
    sender: str
    subject: str
    body: str = ""


#
class Classification(BaseModel):
    category: str
    confidence: float
    reason: str

    @field_validator("category")
    @classmethod

    #
    def validate_category(cls, value: str) -> str:
        """
        Does XYZ.
        Args: XYZ
        Returns: XYZ
        """

        #
        if value not in get_label_names():
            raise ValueError(f"Unknown category: {value}")

        return value


#
@dataclass(frozen=True)
class ProcessingDecision:
    label_name: str
    should_archive: bool
    action: str


#
@dataclass
class ProcessingStats:
    processed: int = 0
    archived: int = 0
    needs_review: int = 0
    errors: int = 0

    #
    def record(
        self,
        decision: ProcessingDecision,
    ) -> None:
        """
        Does XYZ.
        Args: XYZ
        Returns: XYZ
        """

        #
        self.processed += 1

        #
        if decision.should_archive:
            self.archived += 1

        #
        if decision.label_name == NEEDS_REVIEW_LABEL:
            self.needs_review += 1
