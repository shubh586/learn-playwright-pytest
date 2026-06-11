"""
Screenshot Helper — Auto-capture screenshots on test failure
==============================================================

WHY THIS EXISTS:
    When a UI test fails in CI, the browser is headless — you can't see
    what happened. This module captures a screenshot of the browser state
    at the moment of failure and saves it with the test name for easy
    correlation.

INTEGRATION:
    Used by the pytest_runtest_makereport hook in conftest.py.
    Not called directly by tests.
"""

import os
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENSHOT_DIR = os.path.join(PROJECT_ROOT, "screenshots")
TRACE_DIR = os.path.join(PROJECT_ROOT, "traces")


def capture_screenshot(page, test_name):
    """
    Capture a screenshot and save it with the test name.

    Args:
        page: Playwright Page object
        test_name: Name of the failed test

    Returns:
        str: Path to the saved screenshot
    """
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    # Clean test name for use as filename
    safe_name = test_name.replace("/", "_").replace("::", "_").replace("[", "_").replace("]", "")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{safe_name}_{timestamp}.png"
    filepath = os.path.join(SCREENSHOT_DIR, filename)

    try:
        page.screenshot(path=filepath, full_page=True)
        logger.info(f"📸 Screenshot saved: {filepath}")
        return filepath
    except Exception as e:
        logger.error(f"Failed to capture screenshot: {e}")
        return None


def save_trace(context, test_name):
    """
    Save a Playwright trace file for the failed test.

    Args:
        context: Playwright BrowserContext with active tracing
        test_name: Name of the failed test

    Returns:
        str: Path to the saved trace file
    """
    os.makedirs(TRACE_DIR, exist_ok=True)

    safe_name = test_name.replace("/", "_").replace("::", "_").replace("[", "_").replace("]", "")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{safe_name}_{timestamp}.zip"
    filepath = os.path.join(TRACE_DIR, filename)

    try:
        context.tracing.stop(path=filepath)
        logger.info(f"🔍 Trace saved: {filepath}")
        logger.info(f"   View with: playwright show-trace {filepath}")
        return filepath
    except Exception as e:
        logger.error(f"Failed to save trace: {e}")
        return None
