
from unittest.mock import MagicMock, patch

from app.main import can_access_google_page


@patch("app.main.has_internet_connection")
@patch("app.main.valid_google_url")
def test_valid_url_with_internet_connection(
    mock_valid_url: MagicMock,
    mock_internet: MagicMock,
) -> None:
    mock_valid_url.return_value = True
    mock_internet.return_value = True

    assert can_access_google_page("https://www.google.com") == "Accessible"


@patch("app.main.has_internet_connection")
@patch("app.main.valid_google_url")
def test_invalid_url(
    mock_valid_url: MagicMock,
    mock_internet: MagicMock,
) -> None:
    mock_valid_url.return_value = False
    mock_internet.return_value = True

    assert can_access_google_page("https://example.com") == "Not accessible"


@patch("app.main.has_internet_connection")
@patch("app.main.valid_google_url")
def test_no_internet_connection(
    mock_valid_url: MagicMock,
    mock_internet: MagicMock,
) -> None:
    mock_valid_url.return_value = True
    mock_internet.return_value = False

    assert can_access_google_page("https://www.google.com") == "Not accessible"


@patch("app.main.has_internet_connection")
@patch("app.main.valid_google_url")
def test_invalid_url_and_no_internet(
    mock_valid_url: MagicMock,
    mock_internet: MagicMock,
) -> None:
    mock_valid_url.return_value = False
    mock_internet.return_value = False

    assert can_access_google_page("https://example.com") == "Not accessible"
