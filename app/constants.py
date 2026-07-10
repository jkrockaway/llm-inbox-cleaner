# Dictionary of label-description pairs for LLM.
LABELS = {
    "School": "University applications and academic communications",
    "Work": "Direct communications from recruiters and employers (not generic subscriptions)",
    "Personal": "Friends, family, and personal correspondence",
    "Orders & Receipts": "Purchase confirmations, receipts, and shipping notifications",
    "Finance": "Banking, bills, investments, and financial records",
    "Housing": "Apartment, leasing, moving, and building communications",
    "Newsletters": "Recurring newsletters, subscriptions, announcements, and informational content",
}

# Label for low confidence classifications.
NEEDS_REVIEW_LABEL = "NEEDS REVIEW"


# Converts label-description dictionary to label list.
def get_label_names() -> list[str]:
    return list(LABELS.keys())
