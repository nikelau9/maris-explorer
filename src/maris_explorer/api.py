"""Query the MARIS web API."""

from pathlib import Path

import pandas as pd
import requests

from maris_explorer.download import MarisDownloadError
from maris_explorer.query import MarisQuery

BASE_URL = "https://maris.iaea.org/api"


def _get_json(url: str, params: dict | None = None, timeout: int = 60):
    """Send a GET request to the MARIS API and return the decoded JSON."""
    try:
        response = requests.get(url, params=params, timeout=timeout)
    except requests.RequestException as error:
        raise MarisDownloadError(f"Could not connect to {url}") from error

    if response.status_code != 200:
        raise MarisDownloadError(
            f"Request failed with status {response.status_code}: {url}"
        )

    return response.json()


def get_nuclide_id(symbol: str, timeout: int = 60) -> int:
    """Return the MARIS id of a nuclide symbol, such as 'Cs-137'."""
    nuclides = _get_json(f"{BASE_URL}/NuclideLookup/getAll", timeout=timeout)

    wanted = symbol.strip().lower()
    for nuclide in nuclides:
        if nuclide["nusymbol"].lower() == wanted:
            return nuclide["nuclide_Id"]

    raise ValueError(f"Unknown nuclide '{symbol}'")


def download_measurements(
    query: MarisQuery, timeout: int = 120
) -> pd.DataFrame:
    """Download the MARIS measurements that match the query."""
    nuclide_id = get_nuclide_id(query.nuclide, timeout=timeout)
    params = query.to_params(nuclide_id)
    data = _get_json(
        f"{BASE_URL}/Search/getMeasurementData", params=params, timeout=timeout
    )
    df = pd.DataFrame(data)
    if df.empty:
        return df

    # The API has no latitude/longitude filter, so we apply it here
    in_lat = df["latitude"].between(query.lat_min, query.lat_max)
    in_lon = df["longitude"].between(query.lon_min, query.lon_max)
    return df[in_lat & in_lon].reset_index(drop=True)


def save_measurements(df: pd.DataFrame, path: str | Path) -> Path:
    """Save the measurements to a CSV or Excel file, chosen by the extension."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.suffix == ".csv":
        df.to_csv(path, index=False)
    elif path.suffix == ".xlsx":
        df.to_excel(path, index=False)
    else:
        raise ValueError(
            f"Unsupported file type '{path.suffix}'. Use .csv or .xlsx"
        )

    return path
