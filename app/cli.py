import typer
from typing import Optional

from app.config import apply_cli_overrides, LLMProvider
from app.main import run_labeler


# Create command line app.
app = typer.Typer(add_completion=False)


# Specify command line arguments.
@app.command()
def run(
    dry_run: Optional[bool] = typer.Option(
        None,
        "--dry-run",
        help="Run without modifying Gmail (default: off)",
    ),
    archive: Optional[bool] = typer.Option(
        None,
        "--archive",
        help="Archive all labeled emails (default: off)",
    ),
    provider: Optional[LLMProvider] = typer.Option(
        None,
        "--provider",
        help="Override the LLM provider (default: openai)",
    ),
    model: Optional[str] = typer.Option(
        None, "--model", help="Override the configured model (default: gpt-4o-mini)"
    ),
    confidence: Optional[float] = typer.Option(
        None,
        "--confidence",
        help="Override LLM minimum confidence level (default: 0.75)",
        min=0.0,
        max=1.0,
    ),
    limit: Optional[int] = typer.Option(
        None, "--limit", help="Override email retrieval limit (default: 10)"
    ),
):
    """
    Classify Gmail messages using an LLM.
    """

    # Apply command line arguments.
    apply_cli_overrides(
        dry_run=dry_run,
        archive=archive,
        provider=provider,
        model=model,
        confidence=confidence,
        limit=limit,
    )

    # Run email labeling pipeline.
    run_labeler()


# Run command line app when file is executed.
if __name__ == "__main__":
    app()
