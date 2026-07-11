# LLM Inbox Cleaner

A Python command-line application that uses LLMs to classify Gmail messages, apply labels, and optionally archive processed emails.

## Features

- Classify Gmail messages using OpenAI or local Ollama models
- Automatically apply Gmail labels
- Configure custom label categories using `labels.json`
- Route low-confidence classifications to a review label
- Preview changes safely with dry-run mode
- Optionally archive labeled emails for "Inbox Zero"
- Override configuration through the command line
- Generate structured logs for every run
- Includes automated unit tests with `pytest`

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/jkrockaway/llm-inbox-cleaner.git

cd llm-inbox-cleaner
```

---

### 2. Install dependencies

This project uses `uv` for dependency and virtual environment management.

Install the project and its dependencies with:

```bash
uv sync
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

---

### 3. Configure labels and environment variables

Create a `labels.json` file and a `.env` file in the project root.

You can start by copying the example configurations:

```bash
cp labels.example.json labels.json
cp .env.example .env
```

Then, update both files as necessary.

The `labels.json` file defines the available Gmail labels and provides descriptions that help the LLM classify each message.

See below for the provided `labels.example.json` file:

```JSON
{
    "School": "University and academic communications",
    "Work": "Direct communications from recruiters and employers",
    "Personal": "Friends, family, and personal correspondence",
    "Orders & Receipts": "Purchase confirmations, receipts, and shipping notifications",
    "Finance": "Banking, bills, investments, and financial records",
    "Housing": "Apartment, leasing, moving, and building communications",
    "Newsletters": "Recurring newsletters, subscriptions, announcements, and informational content"
}
```

The `.env` file specifies environmental variables.

See below for the provided `.env.example` file:

```text
DRY_RUN=true
ENABLE_ARCHIVING=false

LABELS_FILE=labels.json
REVIEW_LABEL=REVIEW NEEDED

LLM_PROVIDER=openai
LLM_MODEL=gpt-4o-mini
OPENAI_API_KEY=your-api-key-here

MIN_CONFIDENCE=0.75
MAX_CHARACTERS=2000

GMAIL_QUERY=in:inbox
EMAIL_LIMIT=10
```

---

### 4. Configure Gmail API credentials

The Gmail API can be configured as follows:

1. Create a new project in [Google Cloud Console](https://console.cloud.google.com).
2. Navigate to **APIs & Services → Library** and enable the **Gmail API**.
3. Navigate to **APIs & Services → OAuth Consent Screen**, select **External**, complete the required fields, and add the `gmail.modify` scope.
4. Navigate to **APIs & Services → Credentials** and create a new **OAuth Client ID** for a **Desktop App**.
5. Download the generated JSON file and save it in the project root as `credentials.json`

The first time you run the application, a browser window will open requesting permission to access your Gmail account.

After successful authentication, the application will automatically create `token.json`.

This file stores your OAuth refresh token so that you do not need to authenticate on every run.

> **Note:** Keep `credentials.json` and `token.json` private.

---

### 5. Configure LLM credentials

This project supports two language model providers:

* **OpenAI** — Uses hosted models through the OpenAI API.
* **Ollama** — Runs supported models locally on your machine.

Choose the provider that best fits your workflow.

---

#### Using OpenAI

To use OpenAI as the classification provider, you'll need an API key.

Create an account (or sign in) on [OpenAI](https://platform.openai.com).

1. Navigate to the **API Keys** page.
2. Create a new key.
3. Copy the generated key and store it somewhere safe (you won't be able to view it again).
4. Add your API key to your `.env` file.

```bash
OPENAI_API_KEY=your-api-key-here
```

> **Note:** Keep your API key private.

---

#### Using Ollama

Ollama allows you to run language models locally without sending email content to a hosted API.

1. Install [Ollama](https://ollama.com/download) and verify the installation:

```bash
ollama --version
```

2. Choose a supported model and pull it locally. For example:

```bash
ollama pull llama3.2
```

3. If it is not already running, start the Ollama server:

```bash
ollama serve
```

4. Update your `.env` file:

```env
LLM_PROVIDER=ollama
LLM_MODEL=llama3.2
```

---

### 6. Run the application

Preview actions in the command line without modifying Gmail:

```bash
llm-inbox-cleaner --dry-run
```

Run the application and allow it to modify Gmail:

```bash
llm-inbox-cleaner
```

---

## Configuration

The application can be configured through environment variables and command-line options.

Environment variables provide persistent defaults, while CLI options allow one-off overrides without modifying the `.env` file.

| Setting | `.env` | CLI | Default | Description |
|----------|:------:|:---:|---------|-------------|
| `DRY_RUN` | ✅ | ✅ | `False` | Run the application without modifying Gmail (prints results to command line). |
| `ENABLE_ARCHIVING` | ✅ | ✅ | `False` | Archive successfully processed emails. |
| `LABELS_FILE` | ✅ | ❌ | `labels.json` | Path to the JSON file containing classification labels. |
| `REVIEW_LABEL` | ✅ | ❌ | `NEEDS REVIEW` | Label applied to low-confidence classifications. |
| `LLM_PROVIDER` | ✅ | ✅ | `openai` | LLM provider (`openai` or `ollama`). |
| `LLM_MODEL` | ✅ | ✅ | `gpt-4o-mini` | Model used for classification. |
| `OPENAI_API_KEY` | ✅ | ❌ | N/A | OpenAI API key (keep this private). |
| `MIN_CONFIDENCE` | ✅ | ✅ | `0.75` | Minimum confidence required for successful classification. |
| `MAX_CHARACTERS` | ✅ | ❌ | `2000` | Maximum number of email body characters sent to the LLM. |
| `GMAIL_QUERY` | ✅ | ❌ | `in:inbox` | Gmail search query used to retrieve emails. |
| `EMAIL_LIMIT` | ✅ | ✅ | `10` | Maximum number of emails processed per run. |

### CLI Overrides

Below are examples of configuration values being overridden at runtime:

```bash
# Archive successfully processed emails.
llm-inbox-cleaner --archive
```

```bash
# Use local model through Ollama.
llm-inbox-cleaner --provider ollama --model llama3.1:8b
```

```bash
# Lower the confidence threshold and limit the number of emails processed
llm-inbox-cleaner --confidence 0.70 --limit 5
```

The following command can also be used to summarize all available CLI overrides:

```bash
llm-inbox-cleaner --help
```

## Structure

```text
llm-inbox-cleaner
├── app
│   ├── __init__.py             
│   ├── cli.py                  # Initialize command line interface
│   ├── config.py               # Configure app settings
│   ├── display.py              # Define display functions
│   ├── gmail.py                # Connect to Gmail API
│   ├── labels.py               # Manage Gmail labels
│   ├── llm.py                  # Query LLM for classification
│   ├── logger.py               # Set up logging
│   ├── main.py                 # Run pipeline
│   ├── models.py               # Define classes
│   ├── processing.py           # Process emails
│   └── prompts.py              # Build prompt for LLM
├── labels.example.json         # Example labels
├── logs                        # Folder for logs
├── pyproject.toml              
├── README.md                   
├── tests                       
│   ├── conftest.py             
│   ├── test_labels.py          
│   ├── test_llm.py            
│   ├── test_models.py          
│   └── test_processing.py      
└── uv.lock                     
```

## Pipeline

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
            Validate Structured Response
                        │
                        ▼
            Determine Processing Decision
           ┌────────────┴───────────┐
           │                        │
    High Confidence           Low Confidence
    Classification            Classification
           │                        │
           ▼                        ▼
     Apply Category               Apply
         Label                "Needs Review"
           │
           ▼
    Archive (Optional)
```

## Testing

The project includes the following unit tests:

- Gmail label management
- Pydantic model validation
- LLM response parsing
- Processing decision logic
- Confidence threshold edge cases

Run the test suite with:

```bash
uv run pytest
```

## Acknowledgements

This project was heavily inspired by Cole Murray's fantastic [Gmail LLM Labeler](https://github.com/ColeMurray/gmail-llm-labeler) repo.

Portions of this code and documentation were generated using [ChatGPT](https://openai.com).

## License

This project is licensed under the MIT License.