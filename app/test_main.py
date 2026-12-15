from unittest.mock import patch

from app.main import can_access_google_page as access_page


def test_returns_accessible_when_url_is_valid_and_has_internet() -> None:
    with (
        patch("app.main.valid_google_url") as mock_valid,
        patch("app.main.has_internet_connection") as mock_connection,
    ):
        assert (
            access_page(url="https://www.google.com/") == "Accessible"
        )

        mock_valid.assert_called_once_with("https://www.google.com/")
        mock_connection.assert_called_once_with()


def test_returns_not_accessible_when_bad_status() -> None:
    with (
        patch("app.main.valid_google_url", return_value=False),
        patch("app.main.has_internet_connection", return_value=True)
    ):
        assert (
            access_page("https://google.com") == "Not accessible"
        )


def test_returns_not_accessible_when_no_internet() -> None:
    with (
        patch("app.main.has_internet_connection", return_value=False),
        patch("app.main.valid_google_url", return_value=True),
    ):
        assert (
            access_page("https://google.com") == "Not accessible"
        )
