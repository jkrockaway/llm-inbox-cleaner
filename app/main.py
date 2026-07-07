from app.gmail_client import get_recent_emails


def main() -> None:
    emails = get_recent_emails(limit=5)

    for email in emails:
        print("=" * 50)
        print(f"From: {email.sender}")
        print(f"Subject: {email.subject}")


if __name__ == "__main__":
    main()
