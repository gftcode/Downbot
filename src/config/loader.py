import yaml
from .path import validate_config_path

def load_config():
    valid_file = validate_config_path()
    with valid_file.open(encoding="utf-8") as config_file:
        return yaml.safe_load(config_file)

