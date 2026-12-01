from unittest.mock import patch, MagicMock

import pytest
from app.main import can_access_google_page


@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
@pytest.mark.parametrize(
    "url_valid, internet, expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ]
)
def test_valid_internet_connection(
        mock_internet: MagicMock,
        mock_url: MagicMock,
        url_valid: bool,
        internet: bool,
        expected: str,
) -> None:
    mock_url.return_value = url_valid
    mock_internet.return_value = internet

    resulr = can_access_google_page("https://www.google.com")

    assert resulr == expected
