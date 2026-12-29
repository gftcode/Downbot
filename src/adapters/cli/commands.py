import argparse
from collections.abc import Sequence
import sys

import httpx
import requests

from downloader.downloader import download


class DownloadCommand:
    def add_to(self, parser: argparse.ArgumentParser) -> None:
        subparsers = parser.add_subparsers(dest="command", required=True)
        download_parser = subparsers.add_parser(
            "download",
            help="Download a file from a URL",
        )
        download_parser.add_argument("url", help="URL of the file to download")
        download_parser.set_defaults(handler=self.execute)

    @staticmethod
    def execute(args: argparse.Namespace) -> int:
        progress_reported = False

        def report_progress(downloaded_bytes: int, total_bytes: int | None) -> None:
            nonlocal progress_reported
            progress_reported = True
            if total_bytes is not None and total_bytes > 0:
                percentage = downloaded_bytes / total_bytes * 100
                message = (
                    f"\rDownloading: {percentage:5.1f}% "
                    f"({downloaded_bytes}/{total_bytes} bytes)"
                )
            else:
                message = f"\rDownloading: {downloaded_bytes} bytes"
            print(message, end="", flush=True)

        print(f"Starting download: {args.url}")
        try:
            file_path = download(args.url, on_progress=report_progress)
        except (ValueError, httpx.HTTPError, requests.RequestException, OSError) as exc:
            if progress_reported:
                print(file=sys.stderr)
            print(f"Download error: {exc}", file=sys.stderr)
            return 1

        if progress_reported:
            print()
        print(f"Download complete. File saved to: {file_path}")
        return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="downbot",
        description="Download files from the command line",
    )
    DownloadCommand().add_to(parser)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.handler(args)
