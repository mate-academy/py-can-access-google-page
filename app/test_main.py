from unittest import mock

import pytest

from app.main import can_access_google_page


@pytest.mark.parametrize(
    "is_valid_url,has_connection,expected_result",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
    ids=[
        "valid url and connection exists",
        "valid url but no connection",
        "invalid url but connection exists",
        "invalid url and no connection",
    ]
)
def test_can_access_google_page_depends_on_url_and_connection(
        is_valid_url: bool,
        has_connection: bool,
        expected_result: str
) -> None:
    with (
        mock.patch(
            "app.main.valid_google_url", return_value=is_valid_url
        ),
        mock.patch(
            "app.main.has_internet_connection", return_value=has_connection
        ),
    ):
        assert (
            can_access_google_page("https://www.google.com")
            == expected_result
        )
