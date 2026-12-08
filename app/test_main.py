from unittest import mock

import pytest

from app.main import can_access_google_page


@pytest.mark.parametrize(
    ("valid_url", "connection", "expected"),
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_can_access_google_page(
        mock_valid_google_url: mock.Mock,
        mock_has_internet_connection: mock.Mock,
        valid_url: bool,
        connection: bool,
        expected: str
) -> None:
    mock_valid_google_url.return_value = valid_url
    mock_has_internet_connection.return_value = connection
    assert can_access_google_page("https://www.google.com") == expected
