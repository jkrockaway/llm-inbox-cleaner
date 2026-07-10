import base64
from bs4 import BeautifulSoup
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from typing import Any
from app.config import settings
from app.models import Email

# OAuth permission required to read and modify Gmail messages.
SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]

# Create paths for OAuth credentials and user token.
BASE_DIR = Path(__file__).resolve().parent.parent
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"


# Build Gmail API client using OAuth credentials.
def get_gmail_service():

    # Initiate OAuth credentials placeholder.
    creds = None

    # Load OAuth credentials if available.
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES,
        )

    # Authenticate OAuth credentials.
    if not creds or not creds.valid:
        # Refresh expired OAuth credentials.
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        # Launch OAuth to obtain new credentials.
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE,
                SCOPES,
            )

            # Use local server to create OAuth credentials.
            creds = flow.run_local_server(port=0)

        # Cache OAuth credentials.
        TOKEN_FILE.write_text(creds.to_json())

    return build(
        "gmail",
        "v1",
        credentials=creds,
    )


# Extract plain text from a Gmail payload.
def extract_email_body(payload: dict[str, Any]) -> str:

    # Pull email body type and data.
    mime_type = payload.get("mimeType", "")
    body_data = payload.get("body", {}).get("data")

    # Decode text data.
    if mime_type == "text/plain" and body_data:
        return base64.urlsafe_b64decode(body_data).decode(
            "utf-8",
            errors="replace",
        )

    # Create HTML placeholder.
    html_fallback = ""

    # Decode HTML data.
    if mime_type == "text/html" and body_data:
        html = base64.urlsafe_b64decode(body_data).decode(
            "utf-8",
            errors="replace",
        )
        html_fallback = BeautifulSoup(html, "html.parser").get_text(
            separator=" ",
            strip=True,
        )

    # Recursive loop over multi-part payloads.
    for part in payload.get("parts", []):
        part_body = extract_email_body(part)

        # Ignore parts without text.
        if not part_body:
            continue

        # Prefer text parts when available.
        if part.get("mimeType") == "text/plain":
            return part_body

        # Preserve first HTML part as fallback.
        if not html_fallback:
            html_fallback = part_body

    return html_fallback


# Create list of emails from Gmail API.
def get_recent_emails() -> list[Email]:

    # Connect to Gmail API.
    service = get_gmail_service()

    # Pull messages matching Gmail query.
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

    # Extract message IDs and create placeholder for emails.
    messages = results.get("messages", [])
    emails = []

    # Loop across message IDs.
    for message in messages:
        # Pull message data.
        message_data = (
            service.users()
            .messages()
            .get(
                userId="me",
                id=message["id"],
                format="full",
            )
            .execute()
        )

        # Save email payload.
        payload = message_data["payload"]

        # Convert headers into dictionary.
        headers = {
            header["name"]: header["value"] for header in payload.get("headers", [])
        }

        # Convert dictionary into Email model.
        email = Email(
            id=message_data["id"],
            sender=headers.get("From", ""),
            subject=headers.get("Subject", ""),
            body=extract_email_body(payload)[: settings.max_characters],
        )

        # Append formatted email.
        emails.append(email)

    return emails
