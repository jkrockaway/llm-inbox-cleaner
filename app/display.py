from app.config import settings


# Print summary of pre-run arguments.
def print_run_configuration() -> None:

    print()
    print("=" * 75)
    print("LLM Inbox Cleaner")
    print("=" * 75)
    print(f"Dry Run:              {settings.dry_run}")
    print(f"Archive Emails:       {settings.enable_archiving}")
    print(f"LLM Provider:         {settings.llm_provider.value}")
    print(f"LLM Model:            {settings.llm_model}")
    print(f"LLM Min Confidence:   {settings.min_confidence:.2f}")
    print(f"Body Max Characters:  {settings.max_characters:.0f}")
    print(f"Email Query:          {settings.gmail_query}")
    print(f"Email Limit:          {settings.email_limit}")
    print("=" * 75)
    print()


# Print summary of post-run statistics
def print_run_statistics(
    processed: int, archived: int, needs_review: int, errors: int
) -> None:

    print()
    print("=" * 75)
    if settings.dry_run:
        print("Dry run complete, preliminary stats below.")
    else:
        print("Run complete, summary stats below.")
    print("=" * 75)
    print(f"Processed:     {processed}")
    print(f"Archived:      {archived}")
    print(f"Needs Review:  {needs_review}")
    print(f"Errors:        {errors}")
    print()
