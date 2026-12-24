# Downbot

**A lightweight downloader for personal home servers.**

Downbot is an experimental, self-hosted project designed to make downloading files to a home server simple and convenient. Its initial goal is straightforward: provide a small Python application that receives a file URL, downloads the resource, and stores it locally so it can be used by other services or accessed later.

The project is aimed primarily at **home-server and homelab users** who want a simple way to bring content onto their own server — for example, downloading documents, ebooks, images, or other files for personal use.

> **Status: Beta**
>
> Downbot is currently an early beta. It is not yet a polished, install-and-use application: the download URL must be set directly in `src/main.py` before running it. A command-line interface and other ways to submit download requests are planned for the future.

## Why Downbot?

On a personal server, getting a file from the internet onto the machine can involve connecting over SSH, running a download command, or transferring it manually from another device.

Downbot explores a small, self-hosted alternative: a dedicated application that handles the download process and keeps the implementation organized so it can grow over time.

It is intentionally focused on personal and home-server use. It is **not intended to replace production-grade download infrastructure**, nor to compete with mature server-side transfer tools such as `scp`, `curl`, or `wget` in environments where those tools are already the better fit.

## Current functionality

The beta currently includes:

- Downloading a resource from a URL over HTTP.
- Basic URL validation before starting a download.
- Streaming the response to a local file instead of loading the entire file into memory.
- Creating a downloads directory when needed.
- YAML-based configuration loading.
- Initial unit tests for URL validation, configuration loading, and downloader behavior.

## How it works today

At this stage, the URL is hardcoded in `src/main.py`:

```python
from downloader.downloader import download

download("https://example.com/file.pdf")
```

When the application runs, it validates the URL and downloads the response into the project's `downloads/` directory.

The current downloader uses HTTPX for the streamed HTTP request. The URL validation currently uses a HEAD request through Requests.

## Getting started

### Requirements

- Python 3
- pip

### Install dependencies

Clone the repository and enter the project directory:

```bash
git clone https://github.com/gftcode/Downbot.git
cd Downbot
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

### Set the download URL

Open `src/main.py` and replace the example URL with the direct URL of a file you are authorized to download:

```python
from downloader.downloader import download

download("https://example.com/file.pdf")
```

Run the application from the repository root:

```bash
PYTHONPATH=src python src/main.py
```

Downloaded files are currently written to the `downloads/` directory in the project root.

### Run tests

Install the development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run the test suite:

```bash
PYTHONPATH=src pytest
```

## Configuration

The repository includes `config/config.yaml` and an example configuration at `config/config_example.yaml`.

The configuration loader reads the YAML configuration, with a fallback to the example file when the main configuration file is absent. The beta does not yet apply every setting to the download process. In particular, the download directory is currently defined directly in the downloader code, and options such as maximum file size, concurrency, retries, and redirection are not fully implemented.

## Planned direction

The beta is the foundation for a more flexible downloader. Possible future improvements include:

- **CLI:** provide commands to submit URLs and manage downloads without editing Python source code.
- **Reusable core:** keep download, validation, and file-integrity logic independent from the interface used to control the application.
- **Server mode:** allow Downbot to run as a background service and accept requests from other clients.
- **Integrations:** explore optional adapters for platforms such as Telegram or Discord, without making any one platform mandatory.
- **Content discovery:** investigate searching for content by title and retrieving it from legitimate, authorized sources.
- **Home-server integrations:** explore workflows that organize downloaded files for services such as Kavita.

These are ideas for future development, not features available in the current beta.

## Intended use

Downbot is designed for personal home servers and homelabs. Use it to download files that you own, are authorized to access, or that are otherwise legally available for download. The project does not provide content hosting, a book catalog, or a search engine at this stage.

## Contributing

Downbot is an evolving project. Bug reports, suggestions, and contributions are welcome. Please keep in mind that the current beta is still under active development and its interfaces and internal structure may change.

## License

See [LICENSE](LICENSE) for the project's license.
