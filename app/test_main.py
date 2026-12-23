from unittest import mock

import pytest

from app import main


@pytest.mark.parametrize(
    "is_valid_url, is_connected, expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
    ids=[
        "valid url and connection",
        "valid url but no connection",
        "connection but invalid url",
        "invalid url and no connection",
    ],
)
@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_can_access_google_page(
    mocked_valid_url: mock.MagicMock,
    mocked_connection: mock.MagicMock,
    is_valid_url: bool,
    is_connected: bool,
    expected: str,
) -> None:
    mocked_valid_url.return_value = is_valid_url
    mocked_connection.return_value = is_connected

    assert main.can_access_google_page("https://www.google.com") == expected
