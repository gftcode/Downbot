import pytest

from config import path

def test_get_valid_config_file_prefers_config_yaml(tmp_path, monkeypatch):
    config_file = tmp_path / "config.yaml"
    example_file = tmp_path / "config_example.yaml"
    config_file.write_text("download: {}", encoding="utf-8")
    example_file.write_text("download: {directory: ./downloads}", encoding="utf-8")

    monkeypatch.setattr(path, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(path, "CONFIG_PATH_YAML", config_file)

    assert path.get_valid_config_file() == config_file

def test_get_valid_config_file_falls_back_to_example(tmp_path, monkeypatch):
    config_file = tmp_path / "config.yaml"
    example_file = tmp_path / "config_example.yaml"
    example_file.write_text("download: {directory: ./downloads}", encoding="utf-8")

    monkeypatch.setattr(path, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(path, "CONFIG_PATH_YAML", config_file)

    with pytest.warns(UserWarning, match="loading the example configuration"):
        valid_file = path.get_valid_config_file()

    assert valid_file == example_file


def test_get_valid_config_file_raises_when_no_file_exists(tmp_path, monkeypatch):
    config_file = tmp_path / "config.yaml"

    monkeypatch.setattr(path, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(path, "CONFIG_PATH_YAML", config_file)

    with pytest.raises(FileNotFoundError, match="Configuration file not found"):
        path.get_valid_config_file()