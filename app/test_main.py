from unittest.mock import patch

import pytest

from app.main import can_access_google_page


@pytest.mark.parametrize(
    "connected,valid_url,expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
def test_google_access_requires_connection_and_valid_url(
    connected: bool, valid_url: bool, expected: str
) -> None:
    url = "https://www.google.com/"
    with patch("app.main.has_internet_connection", return_value=connected), \
            patch("app.main.valid_google_url", return_value=valid_url):
        assert can_access_google_page(url) == expected
