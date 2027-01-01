from app import main
import pytest


def test_can_access_google_page_when_accessible_ok(
        monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(main, "valid_google_url", lambda url: True)
    monkeypatch.setattr(main, "has_internet_connection", lambda: True)

    result = main.can_access_google_page(
        "https://www.youtube.com/watch?v=wf7o3cNLl8I"
    )
    assert result == "Accessible"


def test_can_access_google_page_when_no_internet(
        monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(main, "valid_google_url", lambda url: True)
    monkeypatch.setattr(main, "has_internet_connection", lambda: False)

    result = main.can_access_google_page(
        "https://www.youtube.com/watch?v=wf7o3cNLl8I"
    )
    assert result == "Not accessible"


def test_can_access_google_page_when_all_false(
        monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(main, "valid_google_url", lambda url: False)
    monkeypatch.setattr(main, "has_internet_connection", lambda: False)

    result = main.can_access_google_page("https://www.google.com/?hl=pl")
    assert result == "Not accessible"


def test_can_access_google_page_when_false_url(
        monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(main, "valid_google_url", lambda url: False)
    monkeypatch.setattr(main, "has_internet_connection", lambda: True)

    result = main.can_access_google_page("https://www.google.com/?hl=pl")
    assert result == "Not accessible"
