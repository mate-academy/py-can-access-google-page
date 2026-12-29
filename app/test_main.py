from unittest import mock

import pytest

from app.main import (
    can_access_google_page,
    has_internet_connection,
    valid_google_url,
)

URL = "https://www.google.com"


@pytest.mark.parametrize(
    "status_code,expected",
    [
        (200, True),
        (201, False),
        (301, False),
        (404, False),
        (500, False),
    ],
)
def test_valid_google_url(status_code: int, expected: bool) -> None:
    with mock.patch("app.main.requests.get") as mocked_get:
        mocked_get.return_value.status_code = status_code
        assert valid_google_url(URL) is expected
        mocked_get.assert_called_once_with(URL)


@pytest.mark.parametrize(
    "hour,expected",
    [
        (0, False),
        (5, False),
        (6, True),
        (12, True),
        (22, True),
        (23, False),
    ],
)
def test_has_internet_connection(hour: int, expected: bool) -> None:
    with mock.patch("app.main.datetime") as mocked_datetime:
        mocked_datetime.datetime.now.return_value.hour = hour
        assert has_internet_connection() is expected


@pytest.mark.parametrize(
    "internet,valid_url,expected",
    [
        (True, True, "Accessible"),
        (True, False, "Not accessible"),
        (False, True, "Not accessible"),
        (False, False, "Not accessible"),
    ],
)
def test_can_access_google_page(
    internet: bool,
    valid_url: bool,
    expected: str,
) -> None:
    with mock.patch(
        "app.main.has_internet_connection",
        return_value=internet,
    ), mock.patch(
        "app.main.valid_google_url",
        return_value=valid_url,
    ):
        assert can_access_google_page(URL) == expected
