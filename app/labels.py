from googleapiclient.discovery import Resource


#
def get_or_create_label(
    service: Resource,
    label_name: str,
) -> str:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    labels = service.users().labels().list(userId="me").execute().get("labels", [])

    #
    for label in labels:
        if label["name"] == label_name:
            return label["id"]

    #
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

    return created_label["id"]


#
class LabelManager:
    #
    def __init__(self, service):
        """
        Does XYZ.
        Args: XYZ
        Returns: XYZ
        """

        self.service = service
        self.cache: dict[str, str] = {}

    #
    def get_label_id(self, label_name: str) -> str:
        """
        Does XYZ.
        Args: XYZ
        Returns: XYZ
        """

        #
        if label_name not in self.cache:
            self.cache[label_name] = get_or_create_label(
                self.service,
                label_name,
            )

        return self.cache[label_name]


#
def apply_label(
    service: Resource,
    message_id: str,
    label_id: str,
) -> None:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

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


#
def archive_email(
    service: Resource,
    message_id: str,
) -> None:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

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
