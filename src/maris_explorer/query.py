"""Build and validate search queries for the MARIS database."""


class MarisQuery:
    """Search filters for MARIS data."""

    SAMPLE_TYPES = ("seawater", "biota", "sediment", "suspended matter")

    def __init__(
        self, sample_type: str, nuclide: str, start_year: int, end_year: int
    ) -> None:
        # Regla 1: normalizar el tipo de muestra
        self.sample_type = sample_type.strip().lower()

        # Regla 2: el tipo tiene que ser uno de los válidos
        if self.sample_type not in self.SAMPLE_TYPES:
            raise ValueError(
                f"Unknown sample type '{sample_type}'. "
                f"Choose one of: {self.SAMPLE_TYPES}"
            )

        # Regla 3: los años no pueden ir al revés
        if start_year > end_year:
            raise ValueError(
                f"start_year ({start_year}) must not be greater than "
                f"end_year ({end_year})"
            )

        self.nuclide = nuclide
        self.start_year = start_year
        self.end_year = end_year
