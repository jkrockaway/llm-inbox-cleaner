from dataclasses import dataclass
from enum import Enum
from pydantic import BaseModel, field_validator

from app.constants import get_label_names, NEEDS_REVIEW_LABEL


# Supported LLM providers.
class LLMProvider(str, Enum):
    OPENAI = "openai"
    OLLAMA = "ollama"


# Initialize email class.
class Email(BaseModel):
    id: str
    sender: str
    subject: str
    body: str = ""


# Initialize validated LLM classification class.
class Classification(BaseModel):
    category: str
    confidence: float
    reason: str

    @field_validator("category")
    @classmethod
    def validate_category(cls, value: str) -> str:

        if value not in get_label_names():
            raise ValueError(f"Unknown category: {value}")

        return value


# Initialize inbox decision class.
@dataclass(frozen=True)
class ProcessingDecision:
    label_name: str
    should_archive: bool
    action: str


# Initialize run statistics class
@dataclass
class ProcessingStats:
    processed: int = 0
    archived: int = 0
    needs_review: int = 0
    errors: int = 0

    # Use decision to increment counters.
    def record(
        self,
        decision: ProcessingDecision,
    ) -> None:

        self.processed += 1

        if decision.should_archive:
            self.archived += 1

        if decision.label_name == NEEDS_REVIEW_LABEL:
            self.needs_review += 1
