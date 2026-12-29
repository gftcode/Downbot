import warnings
from pathlib import Path

CONFIG_DIR = Path(__file__).resolve().parents[2] / "config"
CONFIG_PATH_YAML = CONFIG_DIR / "config.yaml"

def get_valid_config_file(file=None):
    if file is None:
        file = CONFIG_PATH_YAML

    if not file.exists():
        example_path = CONFIG_DIR / "config_example.yaml"

        if not example_path.exists():
            raise FileNotFoundError(
                f"[ERROR] Configuration file not found: {file}. "
                f"Create it or provide {example_path}."
            )
        
        warnings.warn(
            f"[WARNING] {file} not found; loading the example configuration "
            f"{example_path}. Copy the example to config.yaml to customize it.",
            stacklevel=1,
        )
        return example_path
    return file

