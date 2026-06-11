"""
Data Loader — Utilities for loading test data from external files
==================================================================

WHY THIS EXISTS:
    Test data should live outside test code for:
    - Easy modification without touching code
    - Data reuse across multiple tests
    - Clear separation of test logic and test data
    - Support for data-driven testing patterns
"""

import json
import csv
import os
import logging

logger = logging.getLogger(__name__)

# Project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_DATA_DIR = os.path.join(PROJECT_ROOT, "test_data")


def load_json(filename):
    """
    Load test data from a JSON file in test_data/.

    Args:
        filename: Name of the JSON file (e.g., "login_data.json")

    Returns:
        Parsed JSON data (dict or list)
    """
    filepath = os.path.join(TEST_DATA_DIR, filename)
    logger.info(f"Loading test data from: {filepath}")

    with open(filepath, "r") as f:
        return json.load(f)


def load_csv(filename):
    """
    Load test data from a CSV file in test_data/.

    Args:
        filename: Name of the CSV file

    Returns:
        List of dictionaries (one per row)
    """
    filepath = os.path.join(TEST_DATA_DIR, filename)
    logger.info(f"Loading CSV data from: {filepath}")

    with open(filepath, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)


def load_test_data(filename):
    """
    Auto-detect file format and load test data.

    Args:
        filename: Name of the data file (JSON or CSV)

    Returns:
        Parsed data
    """
    if filename.endswith(".json"):
        return load_json(filename)
    elif filename.endswith(".csv"):
        return load_csv(filename)
    else:
        raise ValueError(f"Unsupported file format: {filename}")
