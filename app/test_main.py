from unittest import mock

import pytest

from app.main import can_access_google_page


@pytest.mark.parametrize(
    "is_url_valid,is_connected,access_status",
    [
        pytest.param(
            True, True, "Accessible",
            id="valid url and connection exists"
        ),
        pytest.param(
            True, False, "Not accessible",
            id="valid url but no connection"
        ),
        pytest.param(
            False, True, "Not accessible",
            id="connection exists but url is not valid"
        ),
        pytest.param(
            False, False, "Not accessible",
            id="url is not valid and no connection"
        ),
    ]
)
@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_access_depends_on_valid_url_and_internet_connection(
        mocked_valid_google_url: mock.MagicMock,
        mocked_has_internet_connection: mock.MagicMock,
        is_url_valid: bool,
        is_connected: bool,
        access_status: str
) -> None:
    mocked_valid_google_url.return_value = is_url_valid
    mocked_has_internet_connection.return_value = is_connected

    assert can_access_google_page("https://www.google.com") == access_status
