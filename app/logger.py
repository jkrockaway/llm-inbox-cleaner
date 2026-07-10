import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

# Create logs directory if needed.
Path("logs").mkdir(exist_ok=True)

# Create logger and set level.
logger = logging.getLogger("gmail_labeler")
logger.setLevel(logging.INFO)

# Write logs while handling disk space.
if not logger.handlers:
    handler = RotatingFileHandler(
        "logs/app.log",
        maxBytes=5000000,
        backupCount=5,
    )

    # Format log entries with timestamp, level, and message.
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    # Set formatting and connect handler.
    handler.setFormatter(formatter)
    logger.addHandler(handler)
