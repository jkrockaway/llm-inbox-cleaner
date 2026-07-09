import typer
from typing import Optional
from app.config import apply_cli_overrides
from app.main import run_labeler

#
app = typer.Typer(help="LLM Inbox Cleaner")


#
@app.command()
def run(
    dry_run: bool = typer.Option(
        False, "--dry-run", help="Run without modifying Gmail."
    ),
    provider: Optional[str] = typer.Option(
        None, "--provider", help="Override LLM provider: local or openai."
    ),
    model: Optional[str] = typer.Option(None, "--model", help="Override LLM model."),
    confidence: Optional[float] = typer.Option(
        None, "--confidence", help="Override confidence level."
    ),
    limit: Optional[int] = typer.Option(
        None, "--limit", help="Override email processing limit."
    ),
    archive: bool = typer.Option(
        False, "--archive", help="Archive successfully labeled emails."
    ),
):
    """
    Does XYZ.
    """

    apply_cli_overrides(
        dry_run=dry_run,
        provider=provider,
        model=model,
        confidence=confidence,
        limit=limit,
        archive=archive,
    )
    run_labeler()


#
if __name__ == "__main__":
    app()
