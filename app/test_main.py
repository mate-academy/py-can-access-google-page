from unittest import mock

from app.main import can_access_google_page


def test_can_access_google_page_based_on_url_and_connection() -> None:
    with mock.patch("app.main.valid_google_url") as mocked_url:
        with mock.patch("app.main.has_internet_connection") as mocked_internet:
            mocked_url.return_value = True
            mocked_internet.return_value = True
            assert can_access_google_page(
                "https://www.google.com"
            ) == "Accessible"
            mocked_internet.return_value = False
            assert can_access_google_page(
                "https://www.google.com"
            ) == "Not accessible"
            mocked_internet.return_value = True
            mocked_url.return_value = False
            assert can_access_google_page(
                "https://www.google.com"
            ) == "Not accessible"
