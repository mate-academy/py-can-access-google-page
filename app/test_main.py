from unittest import mock
import pytest
from app.main import can_access_google_page


def test_if_the_function_calls_other_functions() -> None:
    with (mock.patch("app.main.valid_google_url") as mocked_valid_url):
        mocked_valid_url.return_value = True

        with mock.patch(
                "app.main.has_internet_connection") as mocked_has_internet:
            mocked_has_internet.return_value = True

            result = can_access_google_page("https://google.com")
            assert result == "Accessible"


@pytest.mark.parametrize(
    "internet, valid_url, expected",
    [
        (False, True, "Not accessible"),
        (True, False, "Not accessible"),
        (False, False, "Not accessible"),
        (True, True, "Accessible")
    ]
)
def test_if_the_function_works_correctly(
        internet: bool, valid_url: bool, expected: str) -> None:
    with (mock.patch("app.main.valid_google_url") as mocked_valid_url):
        mocked_valid_url.return_value = valid_url

        with mock.patch(
                "app.main.has_internet_connection") as mocked_has_internet:
            mocked_has_internet.return_value = internet

            result = can_access_google_page("https://google.com")
            assert result == expected
