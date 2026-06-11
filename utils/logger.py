"""
Logger — Structured Logging Setup
====================================

WHY THIS EXISTS:
    Centralized logging configuration. Call setup_logging() once at
    session start, and every module gets a properly configured logger
    via logging.getLogger(__name__).

FEATURES:
    - Console handler (colored by level via format)
    - File handler with rotation (prevents disk exhaustion)
    - Per-module logger names (pages.login_page, utils.data_loader)
    - Configurable log level via config

USAGE:
    from utils.logger import setup_logging
    setup_logging(log_level="INFO")

    # In any module:
    import logging
    logger = logging.getLogger(__name__)
    logger.info("Something happened")
"""

import logging
import os
from logging.handlers import RotatingFileHandler

# Project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(PROJECT_ROOT, "logs")


def setup_logging(log_level="INFO", log_file="test_execution.log"):
    """
    Configure the root logger with console and file handlers.

    Args:
        log_level: Minimum log level (DEBUG, INFO, WARNING, ERROR)
        log_file: Log file name (created in logs/ directory)
    """
    # Ensure log directory exists
    os.makedirs(LOG_DIR, exist_ok=True)

    # Create formatters
    console_format = logging.Formatter(
        fmt="%(asctime)s [%(levelname)-8s] %(name)s: %(message)s",
        datefmt="%H:%M:%S"
    )
    file_format = logging.Formatter(
        fmt="%(asctime)s [%(levelname)-8s] %(name)s (%(filename)s:%(lineno)d): %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Get root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))

    # Remove existing handlers (prevent duplicate handlers on re-init)
    root_logger.handlers.clear()

    # Console handler — shows logs in pytest output
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, log_level.upper(), logging.INFO))
    console_handler.setFormatter(console_format)
    root_logger.addHandler(console_handler)

    # File handler — persists logs with rotation
    log_path = os.path.join(LOG_DIR, log_file)
    file_handler = RotatingFileHandler(
        log_path,
        maxBytes=10 * 1024 * 1024,  # 10 MB per file
        backupCount=5,               # Keep 5 rotated files
        encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)  # File captures everything
    file_handler.setFormatter(file_format)
    root_logger.addHandler(file_handler)

    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("playwright").setLevel(logging.WARNING)

    root_logger.info(f"Logging initialized — level={log_level}, file={log_path}")
