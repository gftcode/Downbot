from types import SimpleNamespace

import pytest

from validation.url import validate_url

@pytest.mark.parametrize("url", ["http://exemplo.com", "https://exemplo.com", "ssh://exemplo.com"])
def test_valid_url(monkeypatch, url):
    call = []

    def request_head(url_received, timeout, allow_redirects):
        call.append((url_received, timeout, allow_redirects))
        return SimpleNamespace(status_code=200)

    monkeypatch.setattr("validation.url.requests.head", request_head)

    assert validate_url(url) is True
    assert call == [(url, 10, True)]

@pytest.mark.parametrize("url", ["", "  ", "ftp://exemplo.com/arquivo"])
def test_invalid_url_with_empty_string_and_invalid_scheme(monkeypatch, url):
    def request_unexpected():
        pytest.fail("You should not make an HTTP request call to this URL")

    monkeypatch.setattr("validation.url.requests.head", request_unexpected)

    assert validate_url(url) is False

@pytest.mark.parametrize("statuscode", [505, 404, 500])
def test_url_with_different_status_codes(monkeypatch, statuscode):
    def request_head(_url_received, timeout, allow_redirects):
        return SimpleNamespace(status_code=statuscode)

    monkeypatch.setattr("validation.url.requests.head", request_head)

    assert validate_url("http://exemplo.com") is False
