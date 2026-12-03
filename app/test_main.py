from unittest import mock

import pytest

from app.main import can_access_google_page

URL = "https://www.google.com"


@pytest.mark.parametrize(
    "has_internet, is_valid_url, expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
def test_should_return_expected_result_for_all_combinations(
    has_internet: bool,
    is_valid_url: bool,
    expected: str,
) -> None:
    with (
        mock.patch("app.main.has_internet_connection") as mocked_internet,
        mock.patch("app.main.valid_google_url") as mocked_valid_url,
    ):
        mocked_internet.return_value = has_internet
        mocked_valid_url.return_value = is_valid_url

        assert can_access_google_page(URL) == expected


@pytest.mark.parametrize(
    "url",
    [
        "https://www.google.com",
        "https://www.google.com/",
        "http://google.com",
        "https://example.com",
        "",
    ],
)
def test_should_pass_given_url_to_valid_google_url(url: str) -> None:
    with (
        mock.patch("app.main.has_internet_connection") as mocked_internet,
        mock.patch("app.main.valid_google_url") as mocked_valid_url,
    ):
        mocked_internet.return_value = True
        mocked_valid_url.return_value = True

        can_access_google_page(url)

        mocked_valid_url.assert_called_once_with(url)


def test_should_check_internet_connection_exactly_once() -> None:
    with (
        mock.patch("app.main.has_internet_connection") as mocked_internet,
        mock.patch("app.main.valid_google_url") as mocked_valid_url,
    ):
        mocked_internet.return_value = True
        mocked_valid_url.return_value = True

        can_access_google_page(URL)

        mocked_internet.assert_called_once_with()


def test_should_not_validate_url_when_there_is_no_internet() -> None:
    with (
        mock.patch("app.main.has_internet_connection") as mocked_internet,
        mock.patch("app.main.valid_google_url") as mocked_valid_url,
    ):
        mocked_internet.return_value = False
        mocked_valid_url.return_value = True

        assert can_access_google_page(URL) == "Not accessible"
        mocked_valid_url.assert_not_called()
