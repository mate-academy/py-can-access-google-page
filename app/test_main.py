import pytest
from unittest import mock
from app.main import can_access_google_page


@pytest.mark.parametrize(
    "url,return_value_url, return_value_internet,status",
    [
        ("https://google.com", True, True, "Accessible"),
        ("https://google.com", True, False, "Not accessible"),
        ("https://google.com", False, True, "Not accessible"),
        ("https://google.com", False, False, "Not accessible"),
    ]
)
@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_can_access_google_page(
        mock_has_internet_connection: mock.MagicMock,
        mock_valid_google_url: mock.MagicMock,
        url : str,
        return_value_url : bool,
        return_value_internet : bool,
        status : str
) -> None:
    mock_has_internet_connection.return_value = return_value_internet
    mock_valid_google_url.return_value = return_value_url
    assert can_access_google_page(url) == status
