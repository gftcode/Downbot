# Downbot

Downbot is a lightweight command-line file downloader for personal home servers and homelabs.

It validates an HTTP or HTTPS URL, streams the file to disk, shows download progress, and saves the file in a configured download directory.

## Requirements

- Python 3.10 or newer
- `pip`
- Linux or macOS is recommended for the provided Bash wrapper

## Installation

Clone the repository and enter it:

```bash
git clone https://github.com/gftcode/Downbot.git
cd Downbot
```

Create a virtual environment and install Downbot in editable mode:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Confirm the installation:

```bash
downbot --help
```

## Configuration

Downbot reads `config/config.yaml` from the repository.

Copy the example if it does not exist:

```bash
cp config/config_example.yaml config/config.yaml
```

Set an absolute download directory in `config/config.yaml`:

```yaml
download:
  directory: "/srv/downbot/downloads"
```

The directory is created automatically if it does not exist.

An absolute path is recommended for consistent behavior when the command is run outside the repository directory.

If `config/config.yaml` is missing, Downbot loads `config/config_example.yaml` and emits a warning. Relative directories are resolved from the directory where the command is executed.

## Download a file

Use the URL of a file you own or are authorized to download:

```bash
downbot download "https://example.com/files/document.pdf"
```

Example output:

```text
Starting download: https://example.com/files/document.pdf
Downloading: 100.0% (12345/12345 bytes)
Download complete. File saved to: /srv/downbot/downloads/document/document.pdf
```

The last URL path segment is used as the filename. A subdirectory named after the filename stem is created inside the configured download directory.

## Run from any directory

### Option 1: Bash wrapper

The repository wrapper does not require activating the virtual environment:

```bash
/absolute/path/to/Downbot/downbot.sh download "https://example.com/files/document.pdf"
```

For example:

```bash
~/Downbot/downbot.sh download "https://example.com/files/document.pdf"
```

You can make the wrapper available as `downbot` by creating a symbolic link:

```bash
chmod +x /absolute/path/to/Downbot/downbot.sh
sudo ln -s /absolute/path/to/Downbot/downbot.sh /usr/local/bin/downbot
```

Then run it from any directory:

```bash
downbot --help
downbot download "https://example.com/files/document.pdf"
```

If you move or rename the repository, replace the symbolic link with the new wrapper path.

### Option 2: Shell alias

Add this line to `~/.bashrc` or `~/.zshrc`, replacing the path as needed:

```bash
alias downbot="/absolute/path/to/Downbot/downbot.sh"
```

Reload the shell configuration:

```bash
source ~/.bashrc
```

For Zsh:

```bash
source ~/.zshrc
```

## Run directly during development

With the virtual environment activated:

```bash
python src/main.py download "https://example.com/files/document.pdf"
```

## Run tests

```bash
source .venv/bin/activate
python -m pytest
```

## How it works

- URL validation uses a HEAD request and accepts only configured HTTP schemes.
- HTTPX streams the download response instead of loading the complete file into memory.
- Download progress is reported when the server provides a `Content-Length` header.
- Configuration is loaded from YAML.

The maximum file size, concurrency, retry, and Telegram settings in the example configuration are not yet implemented in the download command.

## Intended use

Use Downbot only for files that you own, are authorized to access, or that are otherwise legally available for download.

## License

See [LICENSE](LICENSE) for the project's license.
