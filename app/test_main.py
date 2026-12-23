import pytest
from unittest.mock import patch, MagicMock
from app import main


@pytest.mark.parametrize("internet_available, url_valid, expected",
                         [
                             (True, True, "Accessible"),
                             (False, True, "Not accessible"),
                             (True, False, "Not accessible"),
                             (False, False, "Not accessible")
                         ],
                         ids=[
                             "interner_is_url_valid",
                             "internet_is_not_url_valid",
                             "internet_is_url_not_valid",
                             "internet_is_not_url_is_not_valid"
                         ]
                         )
@patch("app.main.valid_google_url")
@patch("app.main.has_internet_connection")
def test_access_google_page(
        mock_has_internet_connection: MagicMock,
        mock_valid_google_url: MagicMock,
        internet_available: bool,
        url_valid: bool,
        expected: str
) -> None:
    url = "https://www.google.com"
    mock_has_internet_connection.return_value = internet_available
    mock_valid_google_url.return_value = url_valid
    assert main.can_access_google_page(url) == expected
    mock_has_internet_connection.assert_called_once()
    if internet_available:
        mock_valid_google_url.assert_called_once()
    else:
        mock_valid_google_url.assert_not_called()
