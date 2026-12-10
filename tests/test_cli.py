"""Tests for the command-line interface, without connecting to MARIS."""

import pandas as pd

from maris_explorer import cli


def fake_download(query):
    """Imitate download_measurements with two fixed rows."""
    return pd.DataFrame({"sampleId": [1, 2], "activity": [2.96, 4.07]})


def test_cli_saves_file(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cli, "download_measurements", fake_download)
    output = tmp_path / "data.csv"
    args = (
        "--sample seawater --nuclide Cs-137 --from 1986 --to 1986 --lon-min -6"
    )

    code = cli.main(args.split() + ["-o", str(output)])

    assert code == 0
    assert output.exists()
    assert "Saved 2 measurements" in capsys.readouterr().out


def test_cli_reports_errors(tmp_path, capsys):
    args = "--sample seawater --nuclide Cs-137 --from 2020 --to 1980"

    code = cli.main(args.split() + ["-o", str(tmp_path / "data.csv")])

    assert code == 1
    assert "must not be greater" in capsys.readouterr().err
