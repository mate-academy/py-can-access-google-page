import pytest
from unittest import mock
from app.main import can_access_google_page


@pytest.mark.parametrize(
    "return_value_url,return_value_internet,status",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
    ids=[
        "valid url and connection",
        "no connection",
        "invalid url",
        "invalid url and no connection",
    ],
)
@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_can_access_google_page(
        mock_has_internet_connection: mock.MagicMock,
        mock_valid_google_url: mock.MagicMock,
        return_value_url: bool,
        return_value_internet: bool,
        status: str
) -> None:
    mock_has_internet_connection.return_value = return_value_internet
    mock_valid_google_url.return_value = return_value_url
    assert can_access_google_page("https://google.com") == status
