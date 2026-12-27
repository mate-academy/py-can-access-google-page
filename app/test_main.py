from unittest.mock import patch

import pytest

from app.main import can_access_google_page


@pytest.mark.parametrize(
    "valid_url,connected,expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
    ids=[
        "valid_url_and_connection",
        "valid_url_without_connection",
        "invalid_url_with_connection",
        "invalid_url_without_connection",
    ],
)
def test_can_access_google_page(
    valid_url: bool, connected: bool, expected: str
) -> None:
    with (
        patch("app.main.valid_google_url", return_value=valid_url),
        patch("app.main.has_internet_connection", return_value=connected),
    ):
        assert can_access_google_page("https://www.google.com") == expected
