import pytest
import logging

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper


@pytest.fixture(autouse=True)
def set_caplog_level(caplog: pytest.LogCaptureFixture):
    """Otherwise the INFO logs would not be visible."""
    caplog.set_level(logging.INFO)
