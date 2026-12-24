import pytest

from app import main


@pytest.mark.parametrize(
    "url,is_valid_url,has_connection,expected",
    [
        (
            "https://www.google.com",
            True,
            True,
            "Accessible",
        ),
        (
            "https://www.google.com",
            False,
            True,
            "Not accessible",
        ),
        (
            "https://www.google.com",
            True,
            False,
            "Not accessible",
        ),
        (
            "https://www.google.com",
            False,
            False,
            "Not accessible",
        ),
    ],
)
def test_can_access_google_page(
    url: str,
    is_valid_url: bool,
    has_connection: bool,
    expected: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        main,
        "valid_google_url",
        lambda url: is_valid_url,
    )

    monkeypatch.setattr(
        main,
        "has_internet_connection",
        lambda: has_connection,
    )

    assert main.can_access_google_page(url) == expected
