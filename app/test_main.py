from unittest import mock

import pytest

from app import main

URL = "https://www.google.com"


@pytest.mark.parametrize(
    "is_valid_url, has_internet, expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
@mock.patch("app.main.has_internet_connection")
@mock.patch("app.main.valid_google_url")
def test_can_access_google_page_for_all_mocked_combinations(
        mocked_valid_google_url: mock.MagicMock,
        mocked_has_internet_connection: mock.MagicMock,
        is_valid_url: bool,
        has_internet: bool,
        expected: str
) -> None:
    mocked_valid_google_url.return_value = is_valid_url
    mocked_has_internet_connection.return_value = has_internet

    assert main.can_access_google_page(URL) == expected


@mock.patch("app.main.has_internet_connection", return_value=True)
@mock.patch("app.main.valid_google_url", return_value=True)
def test_should_return_accessible_when_url_valid_and_internet_exists(
        mocked_valid_google_url: mock.MagicMock,
        mocked_has_internet_connection: mock.MagicMock
) -> None:
    assert main.can_access_google_page(URL) == "Accessible"


@mock.patch("app.main.has_internet_connection", return_value=False)
@mock.patch("app.main.valid_google_url", return_value=True)
def test_should_return_not_accessible_when_no_internet_connection(
        mocked_valid_google_url: mock.MagicMock,
        mocked_has_internet_connection: mock.MagicMock
) -> None:
    assert main.can_access_google_page(URL) == "Not accessible"


@mock.patch("app.main.has_internet_connection", return_value=True)
@mock.patch("app.main.valid_google_url", return_value=False)
def test_should_return_not_accessible_when_url_is_not_valid(
        mocked_valid_google_url: mock.MagicMock,
        mocked_has_internet_connection: mock.MagicMock
) -> None:
    assert main.can_access_google_page("https://example.com") == (
        "Not accessible"
    )
