"""Build and validate search queries for the MARIS database."""


class MarisQuery:
    """Search filters for MARIS data."""

    SAMPLE_TYPES = ("seawater", "biota", "sediment", "suspended matter")

    def __init__(
        self, sample_type: str, nuclide: str, start_year: int, end_year: int
    ) -> None:
        self.sample_type = sample_type
        self.nuclide = nuclide
        self.start_year = start_year
        self.end_year = end_year
