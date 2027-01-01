# === Stage 6: Связанная сущность ===
# Project: BrewLog
from datetime import date


class DensityReading:
    """A single specific-gravity measurement taken during fermentation."""

    def __init__(self, reading_date: date, gravity: float,
                 volume: float, brew: dict) -> None:
        self.reading_date = reading_date
        self.gravity = gravity
        self.volume = volume
        self.brew = brew

    def __repr__(self) -> str:
        return (f"DensityReading(date={self.reading_date.isoformat()}, "
                f"gravity={self.gravity}, volume={self.volume}, "
                f"brew={self.brew['name']})")


def add_density_reading(reading_date: date, gravity: float,
                        volume: float, brew: dict, readings: list) -> DensityReading:
    """Append a new density reading to a brew and return the stored record."""
    reading = DensityReading(reading_date, gravity, volume, brew)
    readings.append(reading)
    return reading
