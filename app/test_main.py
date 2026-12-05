from unittest.mock import patch

import pytest

from app import main


@pytest.mark.parametrize(
    ("connected", "valid_url", "expected"),
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
def test_access_requires_connection_and_valid_url(
    connected: bool, valid_url: bool, expected: str
) -> None:
    with patch.object(main, "has_internet_connection", return_value=connected):
        with patch.object(main, "valid_google_url", return_value=valid_url):
            result = main.can_access_google_page("https://www.google.com")

    assert result == expected
