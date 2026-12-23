import pytest
from downloader.downloader import download, get_name_in_url

@pytest.mark.parametrize("url", ("https://example.com/image.jpg",))
def test_get_name_in_url(url):
    got = get_name_in_url(url)
    want = "image.jpg"
    assert got == want

@pytest.mark.parametrize(
    "url",
    ("https://example.com/nonexistent.jpg", "http://example.com/"),
)
def test_download_file_that_doesnt_exist(monkeypatch, url):
    monkeypatch.setattr(
        "downloader.downloader.validate_url",
        lambda _url: False,
    )

    with pytest.raises(ValueError, match="Invalid URL"):
        download(url)
