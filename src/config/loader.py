from io import TextIOWrapper
from pathlib import Path

import yaml
from .path import get_valid_config_file

def load_config() -> TextIOWrapper:
    valid_file: Path = get_valid_config_file()
    with valid_file.open(encoding="utf-8") as config_file:
        return yaml.safe_load(config_file)  # pyright: ignore[reportAny]

