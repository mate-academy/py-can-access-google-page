import pytest
from unittest import mock
from typing import Any
from app.main import can_access_google_page


@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
@pytest.mark.parametrize(
    "is_valid, has_internet, expected",
    (
        [True, True, "Accessible"],
        [True, False, "Not accessible"],
        [False, True, "Not accessible"],
        [False, False, "Not accessible"],
    ),
)
def test_accessibility_by_url_validity_and_internet_availability(
        mock_internet: Any,
        mock_valid_url: Any,
        is_valid: bool,
        has_internet: bool,
        expected: str) -> Any:
    mock_internet.return_value = has_internet
    mock_valid_url.return_value = is_valid
    assert can_access_google_page("https://www.google.com") == expected
