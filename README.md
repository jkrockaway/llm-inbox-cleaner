# LLM Inbox Cleaner

A Python command-line application that uses large language models to classify Gmail messages, apply labels, and optionally archive processed emails.

LLM Inbox Cleaner combines the Gmail API with modern LLMs to automate inbox organization while remaining transparent, configurable, and easy to test. It supports both OpenAI-hosted models and locally hosted Ollama models, allowing users to choose between cloud-based and local inference.

## Features

- Supports both OpenAI and Ollama models
- Reads emails directly from the Gmail API
- Automatically creates and applies Gmail labels
- Optionally archives successfully processed emails
- Routes low-confidence classifications to a `NEEDS REVIEW` label
- Includes a dry-run mode for safe testing
- Configurable through environment variables and CLI options
- Unit tested with `pytest`
- Includes file logging and processing statistics

## Installation

### 1. Clone the repository

```bash
git clone PLACEHOLDER

cd llm-inbox-cleaner
```

### 2. Install dependencies

This project uses **uv** for dependency and virtual environment management.

Install the project and its dependencies with:

```bash
uv sync
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

### 3. Configure environment variables

Create a `.env` file in the project root.

You can start by copying the example configuration:

```bash
cp .env.example .env
```

Then update the values to match your preferred LLM provider and Gmail configuration.

### 4. Configure Gmail API credentials

Create OAuth credentials through Google Cloud and download the client credentials JSON file.

Save the file as:

```text
credentials.json
```

in the project root.

The application will automatically create a `token.json` file the first time you authenticate.

### 5. Run the application

Preview the actions without modifying Gmail:

```bash
llm-inbox-cleaner run --dry-run
```

Process up to 25 emails:

```bash
llm-inbox-cleaner run --limit 25
```

Use a local Ollama model:

```bash
llm-inbox-cleaner run --provider local
```

## Configuration

The application can be configured through either environment variables or command-line options. Environment variables provide persistent defaults, while CLI options allow one-off overrides without modifying the `.env` file.

| Setting | `.env` | CLI | Description |
|----------|:------:|:---:|-------------|
| `LLM_PROVIDER` | ✅ | ✅ | Select the LLM provider (`openai` or `local`) |
| `LLM_MODEL` | ✅ | ✅ | Model used for classification |
| `EMAIL_LIMIT` | ✅ | ✅ | Maximum number of emails to process |
| `MIN_CONFIDENCE` | ✅ | ✅ | Minimum confidence required before automatically labeling an email |
| `ENABLE_ARCHIVING` | ✅ | ✅ | Archive successfully labeled emails |
| `DRY_RUN` | ✅ | ✅ | Preview actions without modifying Gmail |

### Example `.env`

```text
LLM_PROVIDER=openai
LLM_MODEL=gpt-4.1-mini

EMAIL_LIMIT=25
MIN_CONFIDENCE=0.85

ENABLE_ARCHIVING=false
DRY_RUN=true
```

### CLI Overrides

Any configuration value can be overridden at runtime.

Examples:

```bash
# Process 10 emails
llm-inbox-cleaner run --limit 10
```

```bash
# Use a local Ollama model
llm-inbox-cleaner run --provider local
```

```bash
# Lower the confidence threshold
llm-inbox-cleaner run --confidence 0.70
```

```bash
# Archive processed emails
llm-inbox-cleaner run --archive
```

```bash
# Preview actions without modifying Gmail
llm-inbox-cleaner run --dry-run
```

## Gmail API Setup

LLM Inbox Cleaner uses the Gmail API to retrieve messages, apply labels, and optionally archive processed emails.

### 1. Create a Google Cloud project

Create a new project in Google Cloud Console.

### 2. Enable the Gmail API

Navigate to **APIs & Services → Library** and enable the **Gmail API**.

### 3. Configure the OAuth consent screen

Create an OAuth consent screen for a desktop application.

For personal projects, the **External** user type is sufficient.

### 4. Create OAuth credentials

Navigate to:

**APIs & Services → Credentials**

Create a new **OAuth Client ID** for a **Desktop Application**.

Download the generated JSON file.

### 5. Save the credentials

Rename the downloaded file to:

```text
credentials.json
```

and place it in the project root.

### 6. Authenticate

The first time you run the application, a browser window will open requesting permission to access your Gmail account.

After successful authentication, the application will automatically create:

```text
token.json
```

This file stores your OAuth refresh token so that you do not need to authenticate on every run.

> **Important:** Never commit `credentials.json` or `token.json` to GitHub.## Gmail API Setup

## Architecture

The application follows a simple processing pipeline:

```text
                    Gmail API
                         │
                         ▼
              Retrieve Inbox Messages
                         │
                         ▼
             Build Classification Prompt
                         │
                         ▼
               OpenAI or Ollama Model
                         │
                         ▼
         Validate Structured JSON Response
                    (Pydantic)
                         │
                         ▼
          Determine Processing Decision
                         │
            ┌────────────┴────────────┐
            ▼                         ▼
      Apply Gmail Label        Needs Review
            │
            ▼
    Archive (optional)
```

The application is organized into small, focused modules:

| Module | Responsibility |
|---------|----------------|
| `gmail.py` | Retrieve Gmail messages |
| `llm.py` | Communicate with OpenAI or Ollama |
| `processing.py` | Determine labeling and archiving decisions |
| `labels.py` | Create and apply Gmail labels |
| `models.py` | Pydantic models and validation |
| `cli.py` | Command-line interface |

## Technology Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.14** | Core application language |
| **Typer** | Command-line interface |
| **Pydantic** | Validation of structured LLM responses |
| **Gmail API** | Email retrieval and label management |
| **OpenAI API** | Cloud-hosted LLM provider |
| **Ollama** | Local LLM provider |
| **pytest** | Unit testing |
| **uv** | Dependency and virtual environment management |
| **Rich** | Formatted console output and logging |

## Testing

The project includes a comprehensive suite of unit tests covering the core application logic.

Tests include:

- Processing decision logic
- Pydantic model validation
- Gmail label management
- OpenAI response parsing
- Ollama response parsing
- Confidence threshold edge cases
- Error handling for malformed LLM responses

External services are mocked to ensure that tests run quickly and deterministically without requiring network access or Gmail authentication.

Run the test suite with:

```bash
pytest
```

## Future Improvements

Potential future enhancements include:

- GitHub Actions for continuous integration
- User-defined classification rules
- Support for additional email providers
- Batch email classification
- Interactive terminal dashboard
- Classification history and analytics
- Web interface

## Acknowledgements

This project was inspired by the growing capabilities of large language models and the opportunity to apply them to everyday productivity tasks.

It also builds upon Google's Gmail API and the excellent Python ecosystem, including Pydantic, Typer, pytest, and Rich.

This project was originally inspired by the Gmail LLM Labeler project by Cole Murray and was substantially extended with support for multiple LLM providers, configurable CLI options, confidence-based processing, comprehensive testing, and additional software engineering improvements.

## License

This project is licensed under the MIT License.