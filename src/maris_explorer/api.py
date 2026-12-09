"""Query the MARIS web API."""

import requests

from maris_explorer.download import MarisDownloadError

BASE_URL = "https://maris.iaea.org/api"


def get_nuclide_id(symbol: str, timeout: int = 60) -> int:
    """Return the MARIS id of a nuclide symbol, such as 'Cs-137'."""
    url = f"{BASE_URL}/NuclideLookup/getAll"

    try:
        response = requests.get(url, timeout=timeout)
    except requests.RequestException as error:
        raise MarisDownloadError(f"Could not connect to {url}") from error

    if response.status_code != 200:
        raise MarisDownloadError(
            f"Request failed with status {response.status_code}: {url}"
        )

    wanted = symbol.strip().lower()
    for nuclide in response.json():
        if nuclide["nusymbol"].lower() == wanted:
            return nuclide["nuclide_Id"]

    raise ValueError(f"Unknown nuclide '{symbol}'")
