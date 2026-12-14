from unittest import mock
from app.main import can_access_google_page


@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_valid_url_and_internet_connection(
        moched_valid_google_url: mock.Mock,
        moched_has_internet_connection: mock.Mock
) -> None:
    moched_valid_google_url.return_value = True
    moched_has_internet_connection.return_value = True
    assert (
        can_access_google_page("https://google.com") == "Accessible"
    )


@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_invalid_url_and_internet_connection(
        moched_valid_google_url: mock.Mock,
        moched_has_internet_connection: mock.Mock
) -> None:
    moched_valid_google_url.return_value = False
    moched_has_internet_connection.return_value = True
    assert (
        can_access_google_page("https://google.com") == "Not accessible"
    )


@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_valid_url_and_not_internet_connection(
        moched_valid_google_url: mock.Mock,
        moched_has_internet_connection: mock.Mock
) -> None:
    moched_valid_google_url.return_value = True
    moched_has_internet_connection.return_value = False
    assert (
        can_access_google_page("https://google.com") == "Not accessible"
    )


@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_invalid_url_and_not_internet_connection(
        moched_valid_google_url: mock.Mock,
        moched_has_internet_connection: mock.Mock
) -> None:
    moched_valid_google_url.return_value = False
    moched_has_internet_connection.return_value = False
    assert (
        can_access_google_page("https://google.com") == "Not accessible"
    )
