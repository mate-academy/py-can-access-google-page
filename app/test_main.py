from unittest.mock import patch

from app.main import can_access_google_page


def test_valid_url_and_connection_exists() -> None:
    with patch("app.main.urlopen") as mock_urlopen:
        assert can_access_google_page() is True
        mock_urlopen.assert_called_once_with(
            "http://google.com", timeout=5
        )


def test_no_connection() -> None:
    with patch("app.main.urlopen", side_effect=OSError):
        assert can_access_google_page() is False
