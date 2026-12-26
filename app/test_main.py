from unittest.mock import patch

from app.main import can_access_google_page


def test_valid_url_and_connection_exists() -> None:
    with patch(
        "app.main.has_internet_connection", return_value=True
    ), patch(
        "app.main.valid_google_url", return_value=True
    ) as mock_valid:
        result = can_access_google_page("https://google.com")
    assert result == "Accessible"
    mock_valid.assert_called_once_with("https://google.com")


def test_no_connection() -> None:
    with patch(
        "app.main.has_internet_connection", return_value=False
    ), patch("app.main.valid_google_url") as mock_valid:
        result = can_access_google_page("https://google.com")
    assert result == "Not accessible"
    mock_valid.assert_not_called()


def test_invalid_url_and_connection_exists() -> None:
    with patch(
        "app.main.has_internet_connection", return_value=True
    ), patch(
        "app.main.valid_google_url", return_value=False
    ) as mock_valid:
        result = can_access_google_page("https://example.com")
    assert result == "Not accessible"
    mock_valid.assert_called_once_with("https://example.com")
