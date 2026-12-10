"""Command-line interface to download MARIS data."""

import argparse
import sys

from maris_explorer.api import download_measurements, save_measurements
from maris_explorer.download import MarisDownloadError
from maris_explorer.query import MarisQuery


def build_parser() -> argparse.ArgumentParser:
    """Create the parser for the command-line options."""
    parser = argparse.ArgumentParser(
        prog="maris-download",
        description="Download marine radioactivity data from the IAEA MARIS database.",
    )
    parser.add_argument(
        "--sample",
        required=True,
        help="seawater, biota, sediment or 'suspended matter'",
    )
    parser.add_argument(
        "--nuclide", required=True, help="nuclide symbol, e.g. Cs-137"
    )
    parser.add_argument(
        "--from", dest="start_year", type=int, required=True, help="first year"
    )
    parser.add_argument(
        "--to", dest="end_year", type=int, required=True, help="last year"
    )
    parser.add_argument(
        "--lat-min", type=float, default=-90, help="default: -90"
    )
    parser.add_argument(
        "--lat-max", type=float, default=90, help="default: 90"
    )
    parser.add_argument(
        "--lon-min", type=float, default=-180, help="default: -180"
    )
    parser.add_argument(
        "--lon-max", type=float, default=180, help="default: 180"
    )
    parser.add_argument(
        "-o", "--output", required=True, help="output file, .csv or .xlsx"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command-line tool and return the exit code."""
    args = build_parser().parse_args(argv)

    try:
        query = MarisQuery(
            args.sample,
            args.nuclide,
            args.start_year,
            args.end_year,
            lat_min=args.lat_min,
            lat_max=args.lat_max,
            lon_min=args.lon_min,
            lon_max=args.lon_max,
        )
        df = download_measurements(query)
        path = save_measurements(df, args.output)
    except (ValueError, MarisDownloadError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Saved {len(df)} measurements to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
