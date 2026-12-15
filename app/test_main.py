from unittest import mock

import app.main as main_module


@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_should_return_accessible(
        valid_google_url_mock: mock.MagicMock,
        has_internet_connection: mock.MagicMock
) -> None:
    valid_google_url_mock.return_value = True
    has_internet_connection.return_value = True
    result = main_module.can_access_google_page("https://www.google.com")
    valid_google_url_mock.assert_called_once_with("https://www.google.com")
    has_internet_connection.assert_called_once()
    assert result == "Accessible"


@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_should_return_not_accessible_when_url_is_valid(
        valid_google_url_mock: mock.MagicMock,
        has_internet_connection: mock.MagicMock
) -> None:
    valid_google_url_mock.return_value = True
    has_internet_connection.return_value = False
    result = main_module.can_access_google_page("https://www.google.com")
    assert result == "Not accessible"


@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_should_return_not_accessible_when_url_is_invalid(
        valid_google_url_mock: mock.MagicMock,
        has_internet_connection: mock.MagicMock
) -> None:
    valid_google_url_mock.return_value = False
    has_internet_connection.return_value = True
    result = main_module.can_access_google_page("https://www.google.com")
    assert result == "Not accessible"
