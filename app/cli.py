import typer
from enum import Enum
from typing import Optional
from app.config import apply_cli_overrides
from app.main import run_labeler


# Create model provider class.
class LLMProvider(str, Enum):
    OLLAMA = "ollama"
    OPENAI = "openai"


# Create command-line app and configure options.
app = typer.Typer(add_completion=False)


# Specify command-line arguments.
@app.command()
def run(
    dry_run: bool = typer.Option(
        False,
        "--dry-run",
        help="Run without modifying Gmail (off by default).",
        show_default=True,
    ),
    archive: bool = typer.Option(
        False,
        "--archive",
        help="Archive labeled emails (off by default).",
        show_default=True,
    ),
    provider: LLMProvider = typer.Option(
        LLMProvider.OLLAMA,
        "--provider",
        help="Override LLM provider.",
        show_choices=True,
    ),
    model: Optional[str] = typer.Option(
        "llama3.1:8b", "--model", help="Override LLM model.", show_default=True
    ),
    confidence: Optional[float] = typer.Option(
        0.80,
        "--confidence",
        help="Override LLM confidence level.",
        min=0.0,
        max=1.0,
        show_default=True,
    ),
    query: Optional[str] = typer.Option(
        "in:inbox", "--query", help="Override email retrieval query.", show_default=True
    ),
    limit: Optional[int] = typer.Option(
        10, "--limit", help="Override email retrieval limit.", show_default=True
    ),
):
    """
    Classify Gmail messages using an LLM.
    """

    apply_cli_overrides(
        dry_run=dry_run,
        archive=archive,
        provider=provider,
        model=model,
        confidence=confidence,
        query=query,
        limit=limit,
    )
    run_labeler()


# Run command-line app when file is executed.
if __name__ == "__main__":
    app()
