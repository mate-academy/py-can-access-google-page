from unittest import mock

from app.main import can_access_google_page


@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_should_be_accessible_when_url_valid_and_internet_exists(
    mocked_internet: mock.MagicMock,
    mocked_valid_url: mock.MagicMock,
) -> None:
    mocked_valid_url.return_value = True
    mocked_internet.return_value = True
    assert can_access_google_page("https://www.google.com") == "Accessible"


@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_should_not_be_accessible_when_no_internet(
    mocked_internet: mock.MagicMock,
    mocked_valid_url: mock.MagicMock,
) -> None:
    mocked_valid_url.return_value = True
    mocked_internet.return_value = False
    assert can_access_google_page("https://www.google.com") == "Not accessible"


@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_should_not_be_accessible_when_no_valid_url(
    mocked_internet: mock.MagicMock,
    mocked_valid_url: mock.MagicMock,
) -> None:
    mocked_valid_url.return_value = False
    mocked_internet.return_value = True
    assert can_access_google_page("https://www.google.com") == "Not accessible"


@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_should_not_be_accessible_when_no_internet_and_invalid_url(
    mocked_internet: mock.MagicMock,
    mocked_valid_url: mock.MagicMock,
) -> None:
    mocked_valid_url.return_value = False
    mocked_internet.return_value = False
    assert can_access_google_page("https://www.google.com") == "Not accessible"
