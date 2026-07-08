LABELS = {
    "School": "University applications and academic communications",
    "Work": "Job applications, communications from recruiters and employers",
    "Personal": "Friends, family, and personal correspondence",
    "Orders & Receipts": "Purchase confirmations, receipts, and shipping notifications",
    "Finance": "Banking, bills, investments, and financial records",
    "Housing": "Apartment, leasing, moving, and building communications",
    "Newsletters": "Recurring newsletters, announcements, and informational content",
}


def get_label_names() -> list[str]:
    """Return the names of all labels used for classification."""
    return list(LABELS.keys())


if __name__ == "__main__":
    print(settings.dry_run)
