import pytest

from unittest import mock
from app.main import can_access_google_page


@pytest.mark.parametrize(
    ("has_internet", "is_valid_url", "expected"),
    [(True, True, "Accessible"),
     (False, True, "Not accessible"),
     (True, False, "Not accessible"),
     (False, False, "Not accessible"),],
)
@mock.patch("app.main.valid_google_url")
@mock.patch("app.main.has_internet_connection")
def test_is_accessible(mock_has_internet: mock.MagicMock,
                       mock_valid_url: mock.MagicMock,
                       has_internet: bool,
                       is_valid_url: bool,
                       expected: str
                       ) -> None:
    mock_has_internet.return_value = has_internet
    mock_valid_url.return_value = is_valid_url
    result = can_access_google_page("https://www.google.com")

    assert result == expected
