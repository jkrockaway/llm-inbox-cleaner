from googleapiclient.discovery import Resource

from app.config import settings


# Pull new or preexisting labels using Gmail API.
def get_or_create_label(
    service: Resource,
    label_name: str,
) -> str:

    # Only modify Gmail during a live run.
    if not settings.dry_run:
        # Retrieve all preexisting labels from Gmail API.
        labels = service.users().labels().list(userId="me").execute().get("labels", [])

        # Search across preexisting labels.
        for label in labels:
            if label["name"] == label_name:
                return label["id"]

        # Create new label using Gmail API.
        created_label = (
            service.users()
            .labels()
            .create(
                userId="me",
                body={
                    "name": label_name,
                },
            )
            .execute()
        )

    # Create a dummy label ID.
    else:
        created_label = {
            "id": f"dry-run-{label_name}",
            "name": label_name,
        }

    return created_label["id"]


# Create class to cache labels from Gmail API.
class LabelManager:
    def __init__(self, service):

        self.service = service
        self.cache: dict[str, str] = {}

    def get_label_id(self, label_name: str) -> str:

        if label_name not in self.cache:
            self.cache[label_name] = get_or_create_label(
                self.service,
                label_name,
            )

        return self.cache[label_name]


# Apply label to email using Gmail API.
def apply_label(
    service: Resource,
    message_id: str,
    label_id: str,
) -> None:

    (
        service.users()
        .messages()
        .modify(
            userId="me",
            id=message_id,
            body={
                "addLabelIds": [label_id],
            },
        )
        .execute()
    )


# Remove email from inbox using Gmail API.
def archive_email(
    service: Resource,
    message_id: str,
) -> None:

    (
        service.users()
        .messages()
        .modify(
            userId="me",
            id=message_id,
            body={
                "removeLabelIds": ["INBOX"],
            },
        )
        .execute()
    )
