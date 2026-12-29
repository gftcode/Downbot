import yaml
from .path import CONFIG_PATH_YAML, get_valid_config_file

def load_config(file=CONFIG_PATH_YAML):
    valid_file = get_valid_config_file(file)
    with valid_file.open(encoding="utf-8") as config_file:
        return yaml.safe_load(config_file)

