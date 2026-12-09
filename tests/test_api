"""Tests for the api module, without connecting to MARIS."""

import pandas as pd
import pytest
import requests

from maris_explorer import api
from maris_explorer.download import MarisDownloadError
from maris_explorer.query import MarisQuery

FAKE_NUCLIDES = [
    {"nuclide_Id": 33, "nusymbol": "Cs-137"},
    {"nuclide_Id": 12, "nusymbol": "Sr-90"},
]

FAKE_MEASUREMENTS = [
    {"sampleId": 1, "activity": 2.96, "unit": "Bq/m3"},
    {"sampleId": 2, "activity": 4.07, "unit": "Bq/m3"},
]


def fake_get_json(url, params=None, timeout=60):
    """Imitate the MARIS API: return fixed data depending on the URL."""
    if url.endswith("NuclideLookup/getAll"):
        return FAKE_NUCLIDES
    return FAKE_MEASUREMENTS


def test_get_nuclide_id(monkeypatch):
    monkeypatch.setattr(api, "_get_json", fake_get_json)
    assert api.get_nuclide_id(" cs-137 ") == 33


def test_get_nuclide_id_unknown(monkeypatch):
    monkeypatch.setattr(api, "_get_json", fake_get_json)
    with pytest.raises(ValueError):
        api.get_nuclide_id("Xx-999")


def test_download_measurements(monkeypatch):
    monkeypatch.setattr(api, "_get_json", fake_get_json)
    query = MarisQuery("seawater", "Cs-137", 1986, 1986)

    df = api.download_measurements(query)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2


@pytest.mark.parametrize("name", ["data.csv", "data.xlsx"])
def test_save_measurements(tmp_path, name):
    df = pd.DataFrame(FAKE_MEASUREMENTS)
    path = api.save_measurements(df, tmp_path / "sub" / name)
    assert path.exists()


def test_save_measurements_bad_extension(tmp_path):
    df = pd.DataFrame(FAKE_MEASUREMENTS)
    with pytest.raises(ValueError):
        api.save_measurements(df, tmp_path / "data.pdf")


def test_get_json_raises_on_connection_error(monkeypatch):
    def broken_get(url, params=None, timeout=60):
        raise requests.ConnectionError("no network")

    monkeypatch.setattr(requests, "get", broken_get)
    with pytest.raises(MarisDownloadError):
        api._get_json("https://example.org")