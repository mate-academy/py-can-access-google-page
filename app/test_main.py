from pytest import MonkeyPatch

import app.main as main


def test_url_and_internet_return_true(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(main, "has_internet_connection", lambda: True)
    monkeypatch.setattr(main, "valid_google_url", lambda url: True)
    assert main.can_access_google_page("") == "Accessible"


def test_valid_google_url_return_false(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(main, "has_internet_connection", lambda: True)
    monkeypatch.setattr(main, "valid_google_url", lambda url: False)
    assert main.can_access_google_page("") == "Not accessible"


def test_has_internet_connection_return_false(
        monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(main, "has_internet_connection", lambda: False)
    monkeypatch.setattr(main, "valid_google_url", lambda url: True)
    assert main.can_access_google_page("") == "Not accessible"


def test_has_internet_connection_and_valid_google_url_return_false(
        monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(main, "has_internet_connection", lambda: False)
    monkeypatch.setattr(main, "valid_google_url", lambda url: False)
    assert main.can_access_google_page("") == "Not accessible"
