"""Build and validate search queries for the MARIS database."""


class MarisQuery:
    """Search filters for MARIS data."""

    SAMPLE_TYPES = ("seawater", "biota", "sediment", "suspended matter")

    def __init__(
        self, sample_type: str, nuclide: str, start_year: int, end_year: int
    ) -> None:
        # Normalize sample type
        self.sample_type = sample_type.strip().lower()

        # Sample type must be one of SAMPLE_TYPES
        if self.sample_type not in self.SAMPLE_TYPES:
            raise ValueError(
                f"Unknown sample type '{sample_type}'. "
                f"Choose one of: {self.SAMPLE_TYPES}"
            )

        # Year range must not be reversed
        if start_year > end_year:
            raise ValueError(
                f"start_year ({start_year}) must not be greater than "
                f"end_year ({end_year})"
            )

        self.nuclide = nuclide
        self.start_year = start_year
        self.end_year = end_year

    def __repr__(self) -> str:
        """Return a string that shows how to recreate the query."""
        return (
            f"{type(self).__name__}("
            f"sample_type={self.sample_type!r}, "
            f"nuclide={self.nuclide!r}, "
            f"start_year={self.start_year}, "
            f"end_year={self.end_year})"
        )
