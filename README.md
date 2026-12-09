# maris-explorer

[![Tests](https://github.com/nikelau9/maris-explorer/actions/workflows/tests.yml/badge.svg)](https://github.com/nikelau9/maris-explorer/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A Python package to download and analyse marine radioactivity data from the
IAEA **MARIS** database (Marine Radioactivity Information System).

> 🚧 **Work in progress.** Data download and query validation are implemented;
> data cleaning and analysis are coming next.

## Installation

```bash
git clone https://github.com/nikelau9/maris-explorer.git
cd maris-explorer
pip install -e ".[dev]"
```

## Quick example

```python
from maris_explorer.query import MarisQuery

query = MarisQuery("seawater", "Cs-137", 1980, 2020)
print(query)
# MarisQuery(sample_type='seawater', nuclide='Cs-137', start_year=1980, end_year=2020)
```

## Running the tests

```bash
pytest
```

Tests run automatically on every push with GitHub Actions (Python 3.10–3.12).

## Author

**Unai Abascal Ruiz**: Physicist and electronic engineer (MSc in Nuclear Physics, University of Seville).

## License

MIT, see [LICENSE](LICENSE).