import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

#
Path("logs").mkdir(exist_ok=True)

#
logger = logging.getLogger("gmail_labeler")
logger.setLevel(logging.INFO)

#
if not logger.handlers:
    handler = RotatingFileHandler(
        "logs/app.log",
        maxBytes=5_000_000,
        backupCount=5,
    )

    #
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    #
    handler.setFormatter(formatter)

    #
    logger.addHandler(handler)
