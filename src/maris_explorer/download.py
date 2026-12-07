"""Download data from the IAEA MARIS database."""

from pathlib import Path

import requests


class MarisDownloadError(Exception):
    """Raised when an error occurs when data is downloaded from MARIS."""


def data_download(url: str, path: str | Path, timeout: int = 60) -> int:
    """Download the required data from MARIS and save to path."""

    try:
        response = requests.get(url, timeout=timeout)

    except requests.RequestException as error:
        raise MarisDownloadError(f"Could not connect to {url}") from error

    if response.status_code != 200:
        raise MarisDownloadError(
            f"Download failed with status {response.status_code}: {url}"
        )

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path.write_text(response.text, encoding="utf-8")
