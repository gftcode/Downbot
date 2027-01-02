
from collections.abc import Callable
from pathlib import Path
from urllib.parse import urlsplit

import httpx

from config.loader import load_config
from validation.url import validate_url


def download(
    url: str,
    on_progress: Callable[[int, int | None], None] | None = None,
) -> Path:
    if not validate_url(url):
        raise ValueError("Invalid URL")

    download_dir = get_download_directory()
    download_dir.mkdir(parents=True, exist_ok=True)

    filename = get_name_in_url(url)

    if not filename:
        raise ValueError("Could not determine filename from URL")

    with httpx.stream("GET", url) as response:
        response.raise_for_status()

        content_length = response.headers.get("content-length")
        total_bytes = int(content_length) if content_length is not None else None
        target_dir = create_folder_from_filename(filename, download_dir)
        file_path = target_dir / filename

        with file_path.open("wb") as f:
            downloaded_bytes = 0
            for chunk in response.iter_bytes():
                f.write(chunk)
                downloaded_bytes += len(chunk)
                if on_progress is not None:
                    on_progress(downloaded_bytes, total_bytes)

    return file_path


def create_folder_from_filename(filename: str, download_dir: Path) -> Path:
    directory_name = Path(filename).stem

    target_dir = download_dir / directory_name
    target_dir.mkdir(parents=True, exist_ok=True)

    return target_dir


def get_name_in_url(url: str) -> str:
    parsed = urlsplit(url)
    return Path(parsed.path).name


def get_download_directory() -> Path:
    config = load_config()
    return Path(config["download"]["directory"]).expanduser()  # pyright: ignore[reportIndexIssue]
