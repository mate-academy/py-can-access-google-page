from app.main import can_access_google_page

import pytest
from unittest import mock


@pytest.mark.parametrize(
    "valid_url,has_connection, expected_result",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_can_access_google_page_status(
        mock_valid_url: mock.MagicMock,
        mock_has_connection: mock.MagicMock,
        valid_url: bool,
        has_connection: bool,
        expected_result: str,
) -> None:
    mock_valid_url.return_value = valid_url
    mock_has_connection.return_value = has_connection
    test_access_google_page = "https://www.google.com"
    assert can_access_google_page(test_access_google_page) == expected_result
