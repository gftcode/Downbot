from config import loader


def test_load_config_loads_yaml_file(tmp_path, monkeypatch):
    config_file = tmp_path / "config.yaml"
    config_file.write_text(
        "download:\n"
        "  directory: .downloads\n"
        "  max_concurrent_downloads: 2\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(loader, "get_valid_config_file", lambda _file: config_file)

    config = loader.load_config()

    assert config == {
        "download": {
            "directory": ".downloads",
            "max_concurrent_downloads": 2
        }
    }