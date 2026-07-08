from pydantic import BaseModel, field_validator
from app.constants import get_label_names


class Email(BaseModel):
    id: str
    sender: str
    subject: str
    body: str = ""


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
