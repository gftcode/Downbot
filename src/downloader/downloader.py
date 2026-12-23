from urllib.parse import urlsplit

from validation.url import validate_url
from pathlib import Path
import httpx

def download(url: str):
  if not validate_url(url):
    raise ValueError("Invalid URL")

  with httpx.stream("GET", url) as response:
    response.raise_for_status()
    download_dir = Path("./downloads")
    download_dir.mkdir(parents=True, exist_ok=True)

    file_path = download_dir / get_name_in_url(url)

    with file_path.open("wb") as f:
      for chunk in response.iter_bytes():
        f.write(chunk)

def get_name_in_url(url: str) -> str:
    parsed = urlsplit(url)
    return Path(parsed.path).name