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


def test_download_reports_progress(monkeypatch, tmp_path):
    class FakeResponse:
        headers = {"content-length": "5"}

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return None

        def raise_for_status(self):
            pass

        def iter_bytes(self):
            yield b"he"
            yield b"llo"

    monkeypatch.setattr("downloader.downloader.validate_url", lambda _url: True)
    monkeypatch.setattr(
        "downloader.downloader.get_download_directory",
        lambda: tmp_path,
    )
    monkeypatch.setattr(
        "downloader.downloader.httpx.stream",
        lambda *_args, **_kwargs: FakeResponse(),
    )
    progress = []

    file_path = download(
        "https://example.com/file.txt",
        on_progress=lambda downloaded, total: progress.append((downloaded, total)),
    )

    assert progress == [(2, 5), (5, 5)]
    assert file_path.read_bytes() == b"hello"
