from unittest import mock

import pytest

from app.main import can_access_google_page


@pytest.mark.parametrize(
    "url_valid, internet, expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_can_access_google_page(
    mock_valid_url: bool,
    mock_internet: bool,
    url_valid: bool,
    internet: bool,
    expected: str,
):
    mock_valid_url.return_value = url_valid
    mock_internet.return_value = internet

    assert can_access_google_page("https://www.google.com") == expected
