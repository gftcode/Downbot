# Downbot

Command-line interface for downloading files from URLs.

## Development installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## Usage

```bash
downbot --help
downbot download "https://example.com/file.zip"
```

The command displays download progress and the path to the saved file. You can
also run it directly during development:

```bash
python src/main.py download "https://example.com/file.zip"
```

To run from any directory without activating the virtual environment, use the
Bash wrapper with the repository path:

```bash
/path/to/Downbot/downbot.sh download "https://example.com/file.zip"
```