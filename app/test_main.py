from unittest.mock import patch
from app.main import can_access_google_page


def test_can_access_google_page() -> None:
    with (
        patch("app.main.valid_google_url") as valid_google_url,
        patch("app.main.has_internet_connection") as has_internet_connection,
    ):
        valid_google_url.return_value = True
        has_internet_connection.return_value = True

        assert can_access_google_page("url") == "Accessible"

        valid_google_url.return_value = False
        has_internet_connection.return_value = True

        assert can_access_google_page("url") == "Not accessible"

        valid_google_url.return_value = True
        has_internet_connection.return_value = False

        assert can_access_google_page("url") == "Not accessible"
