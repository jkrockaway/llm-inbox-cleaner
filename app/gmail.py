from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from app.config import settings
from app.models import Email

#
SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]

#
BASE_DIR = Path(__file__).resolve().parent.parent
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"


#
def get_gmail_service():
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    creds = None

    #
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES,
        )

    #
    if not creds or not creds.valid:
        #
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        #
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE,
                SCOPES,
            )

            #
            creds = flow.run_local_server(port=0)

        #
        TOKEN_FILE.write_text(creds.to_json())

    #
    service = build(
        "gmail",
        "v1",
        credentials=creds,
    )

    return service


#
def get_recent_emails() -> list[Email]:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    service = get_gmail_service()

    #
    results = (
        service.users()
        .messages()
        .list(
            userId="me",
            q=settings.gmail_query,
            maxResults=settings.email_limit,
        )
        .execute()
    )

    #
    messages = results.get("messages", [])
    emails = []

    #
    for message in messages:
        #
        msg = (
            service.users()
            .messages()
            .get(
                userId="me",
                id=message["id"],
                format="metadata",
            )
            .execute()
        )

        #
        headers = {
            header["name"]: header["value"] for header in msg["payload"]["headers"]
        }

        #
        email = Email(
            id=msg["id"],
            sender=headers.get("From", ""),
            subject=headers.get("Subject", ""),
        )

        #
        emails.append(email)

    return emails
