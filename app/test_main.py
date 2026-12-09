from unittest.mock import patch, MagicMock
from app.main import can_access_google_page


@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
def test_can_access_google_page_both_true(
        mock_internet: MagicMock, mock_url: MagicMock) -> None:
    mock_internet.return_value = True
    mock_url.return_value = True
    assert (can_access_google_page("https://www.google.com")
            == "Accessible")


@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
def test_can_access_google_page_bad_url(
        mock_internet: MagicMock, mock_url: MagicMock) -> None:
    mock_internet.return_value = True
    mock_url.return_value = False
    assert (can_access_google_page("https://www.google.com")
            == "Not accessible")


@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
def test_can_access_google_page_no_internet(
        mock_internet: MagicMock, mock_url: MagicMock) -> None:
    mock_internet.return_value = False
    mock_url.return_value = True
    assert (can_access_google_page("https://www.google.com")
            == "Not accessible")


@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
def test_can_access_google_page_both_bad(
        mock_internet: MagicMock, mock_url: MagicMock) -> None:
    mock_internet.return_value = False
    mock_url.return_value = False
    assert (can_access_google_page("https://www.google.com")
            == "Not accessible")
