from app.config import settings


#
def print_run_configuration() -> None:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    print()
    print("=" * 75)
    print("LLM Inbox Cleaner")
    print("=" * 75)
    print(f"Provider:         {settings.llm_provider}")
    print(f"Model:            {settings.llm_model}")
    print(f"Email Limit:      {settings.email_limit}")
    print(f"Dry Run:          {settings.dry_run}")
    print(f"Archive Emails:   {settings.enable_archiving}")
    print(f"Min Confidence:   {settings.min_confidence:.2f}")
    print("=" * 75)
    print()


#
def print_run_statistics(
    processed: int, archived: int, needs_review: int, errors: int
) -> None:
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    print()
    print("=" * 75)
    if settings.dry_run:
        print("Dry run complete!  Preliminary stats below.")
    else:
        print("Run complete!  Stats below.")
    print("=" * 75)
    print(f"Processed:     {processed}")
    print(f"Archived:      {archived}")
    print(f"Needs Review:  {needs_review}")
    print(f"Errors:        {errors}")
    print()
