from unittest import mock

import pytest

from app import main


@pytest.mark.parametrize(
    "is_valid_url,has_connection,expected_result",
    [
        pytest.param(
            True, True, "Accessible", id="valid url and connection exists"
        ),
        pytest.param(
            True, False, "Not accessible", id="valid url but no connection"
        ),
        pytest.param(
            False, True, "Not accessible", id="invalid url with connection"
        ),
        pytest.param(
            False, False, "Not accessible", id="invalid url and no connection"
        ),
    ],
)
@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_google_page_accessible_only_with_valid_url_and_connection(
    mocked_valid_google_url: mock.MagicMock,
    mocked_has_internet_connection: mock.MagicMock,
    is_valid_url: bool,
    has_connection: bool,
    expected_result: str,
) -> None:
    mocked_valid_google_url.return_value = is_valid_url
    mocked_has_internet_connection.return_value = has_connection

    result = main.can_access_google_page("https://www.google.com")

    assert result == expected_result
