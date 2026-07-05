import logging
import os

from app.core.config import settings

# Create log directory
os.makedirs(settings.LOG_DIR, exist_ok=True)

logger = logging.getLogger("csv_import_service")
logger.setLevel(logging.INFO)

# Avoid duplicate handlers when reloading
if not logger.handlers:

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    # File Logger
    file_handler = logging.FileHandler(
        os.path.join(settings.LOG_DIR, "app.log")
    )
    file_handler.setFormatter(formatter)

    # Console Logger
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)