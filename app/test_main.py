from unittest import mock
import pytest

from app import main


@pytest.mark.parametrize(
    "internet_connection, valid_url, expected",
    [
        (True, True, "Accessible"),
        (False, True, "Not accessible"),
        (True, False, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
def test_should_return_accessible_only_when_internet_exists_and_url_is_valid(
        internet_connection: bool,
        valid_url: bool,
        expected: str) -> None:
    with mock.patch(
            "app.main.has_internet_connection",
            return_value=internet_connection
    ):
        with mock.patch(
                "app.main.valid_google_url",
                return_value=valid_url
        ):
            assert main.can_access_google_page(
                "https://example.com/"
            ) == expected
