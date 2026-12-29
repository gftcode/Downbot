from adapters.cli import commands


def test_download_command_passes_url_to_downloader(monkeypatch, capsys, tmp_path):
    calls = []

    def fake_download(url, on_progress):
        calls.append(url)
        on_progress(3, 10)
        on_progress(10, 10)
        return tmp_path / "file.zip"

    monkeypatch.setattr(commands, "download", fake_download)

    result = commands.main(["download", "https://example.com/file.zip"])
    output = capsys.readouterr().out

    assert result == 0
    assert calls == ["https://example.com/file.zip"]
    assert "Downloading:  30.0% (3/10 bytes)" in output
    assert "Downloading: 100.0% (10/10 bytes)" in output
    assert f"Download complete. File saved to: {tmp_path / 'file.zip'}" in output


def test_download_command_reports_errors(monkeypatch, capsys):
    def failed_download(_url, on_progress):
        raise ValueError("Invalid URL")

    monkeypatch.setattr(commands, "download", failed_download)

    result = commands.main(["download", "not-a-url"])
    captured = capsys.readouterr()

    assert result == 1
    assert "Download error: Invalid URL" in captured.err
    assert "Download complete" not in captured.out
