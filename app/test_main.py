import pytest
from app import main


@pytest.mark.parametrize(
    "has_internet, is_valid_url, url, expected",
    [
        (True, True, "https://google.com", "Accessible"),
        (True, False, "https://not-google.com", "Not accessible"),
        (False, True, "https://google.com", "Not accessible"),
        (False, False, "https://not-google.com", "Not accessible"),
    ],
)
def test_can_access_google_page_by_connection_and_url_validity(
    has_internet: bool,
    is_valid_url: bool,
    url: str,
    expected: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:

    def has_internet_mock() -> bool:
        return has_internet

    def is_valid_url_mock(_: str) -> bool:
        return is_valid_url

    monkeypatch.setattr(main,
                        "valid_google_url",
                        is_valid_url_mock)
    monkeypatch.setattr(main,
                        "has_internet_connection",
                        has_internet_mock)
    assert main.can_access_google_page(url) == expected
