from urllib.parse import urlsplit

import requests

def validate_url(url: str) -> bool:
    if url.strip() == "":
        return False

    parsed = urlsplit(url)
    if not parsed.scheme in ("http", "https"):
        return False

    # TODO: Make a timeout change with the value of the config.yaml file
    r = requests.get(url, timeout=10) 
    if not r.status_code == 200:
        return False
    return True

