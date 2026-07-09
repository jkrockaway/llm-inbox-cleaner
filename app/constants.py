#
LABELS = {
    "School": "University applications and academic communications",
    "Work": "Direct communications from recruiters and employers (not generic subscriptions)",
    "Personal": "Friends, family, and personal correspondence",
    "Orders & Receipts": "Purchase confirmations, receipts, and shipping notifications",
    "Finance": "Banking, bills, investments, and financial records",
    "Housing": "Apartment, leasing, moving, and building communications",
    "Newsletters": "Recurring newsletters, subscriptions, announcements, and informational content",
}

#
NEEDS_REVIEW_LABEL = "NEEDS REVIEW"


#
def get_label_names() -> list[str]:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    return list(LABELS.keys())
