"""Tests for the MarisQuery class."""

import pytest

from maris_explorer.query import MarisQuery


def test_sample_type_is_normalized():
    q = MarisQuery("  SeaWater ", "Cs-137", 1980, 2020)
    assert q.sample_type == "seawater"


def test_same_start_and_end_year_is_allowed():
    q = MarisQuery("biota", "Cs-137", 1986, 1986)
    assert q.end_year == q.start_year


def test_unknown_sample_type_raises():
    with pytest.raises(ValueError):
        MarisQuery("agua", "Cs-137", 1980, 2020)


def test_reversed_years_raise():
    with pytest.raises(ValueError, match="must not be greater"):
        MarisQuery("seawater", "Cs-137", 2020, 1980)


def test_repr():
    q = MarisQuery("seawater", "Cs-137", 1980, 2020)
    assert repr(q) == (
        "MarisQuery(sample_type='seawater', nuclide='Cs-137', "
        "start_year=1980, end_year=2020, "
        "lat_min=-90, lat_max=90, lon_min=-180, lon_max=180)"
    )


@pytest.mark.parametrize(
    "box",
    [
        {"lat_min": -100},
        {"lat_min": 50, "lat_max": 40},
        {"lon_max": 200},
        {"lon_min": 10, "lon_max": -10},
    ],
)
def test_invalid_coordinates_raise(box):
    with pytest.raises(ValueError):
        MarisQuery("seawater", "Cs-137", 1980, 2020, **box)
