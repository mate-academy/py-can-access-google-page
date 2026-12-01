from unittest.mock import Mock, patch

import pytest

from app.main import can_access_google_page


@pytest.mark.parametrize(
    "has_internet, is_valid_url, expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ]
)
@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
def test_should_return_correct_answer_for_every_combination(
    mocked_has_internet: Mock,
    mocked_valid_url: Mock,
    has_internet: bool,
    is_valid_url: bool,
    expected: str,
) -> None:
    mocked_has_internet.return_value = has_internet
    mocked_valid_url.return_value = is_valid_url

    assert can_access_google_page("https://www.google.com") == expected
    mocked_has_internet.assert_called_once()


@pytest.mark.parametrize(
    "url",
    ["https://www.google.com", "http://google.com", "", "not a url"],
)
@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
def test_should_pass_given_url_to_valid_google_url(
    mocked_has_internet: Mock,
    mocked_valid_url: Mock,
    url: str
) -> None:
    mocked_has_internet.return_value = True
    mocked_valid_url.return_value = True

    can_access_google_page(url)

    mocked_valid_url.assert_called_once_with(url)


@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
def test_should_not_check_url_when_there_is_no_internet(
        mocked_has_internet: Mock,
        mocked_valid_url: Mock,
) -> None:
    mocked_has_internet.return_value = False

    result = can_access_google_page("https://www.google.com")

    assert result == "Not accessible"
    mocked_valid_url.assert_not_called()
