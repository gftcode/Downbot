from urllib.parse import urlsplit
import requests

from config.loader import load_config

def validate_url(url: str) -> bool:
    if not url or url.strip() == "":
        return False

    parsed = urlsplit(url)
    if not parsed.netloc:
        return False

    http = load_config()["http"]  # pyright: ignore[reportIndexIssue]
    schemes_supported = http["supported_schemes"]

    if parsed.scheme not in schemes_supported:
        return False

    r = requests.head(url, timeout=http["timeout"], allow_redirects=True)

    if r.status_code != 200:
        return False

    return True
