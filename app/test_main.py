from unittest import mock
from app.main import can_access_google_page


@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_valid_google_url_and_has_internet_connection(
        mocked_has_internet_connection: mock.MagicMock,
        mocked_google_url: mock.MagicMock,
) -> None:
    mocked_google_url.return_value = True
    mocked_has_internet_connection.return_value = True
    response = can_access_google_page("https://www.google.com")
    assert response == "Accessible"


@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_not_valid_google_url_and_has_internet_connection(
        mocked_has_internet_connection: mock.MagicMock,
        mocked_google_url: mock.MagicMock,
) -> None:
    mocked_google_url.return_value = False
    mocked_has_internet_connection.return_value = True
    response = can_access_google_page("https://www.google.com")
    assert response == "Not accessible"


@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_valid_google_url_and_has_not_internet_connection(
        mocked_has_internet_connection: mock.MagicMock,
        mocked_google_url: mock.MagicMock,
) -> None:
    mocked_google_url.return_value = True
    mocked_has_internet_connection.return_value = False
    response = can_access_google_page("https://www.google.com")
    assert response == "Not accessible"
