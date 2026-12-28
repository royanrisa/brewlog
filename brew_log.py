# === Stage 1: Каркас модуля ===
# Project: BrewLog
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import List


@dataclass
class Brew:
    """A home-brewing batch."""

    name: str
    style: str
    volume: float
    brew_date: date = field(default_factory=date.today)


def make_demo_brews() -> List[Brew]:
    """Return a few sample brew records for demonstration."""

    return [
        Brew(name="Winter Wheat", style="Wheat Beer", volume=20.0, brew_date=date(2024, 1, 15)),
        Brew(name="Amber Ale", style="Amber Ale", volume=23.5, brew_date=date(2024, 3, 22)),
        Brew(name="IPA", style="India Pale Ale", volume=25.0, brew_date=date(2024, 5, 10)),
    ]


def main() -> None:
    """Print a short overview of the demo data."""

    for brew in make_demo_brews():
        print(f"{brew.name} | {brew.style} | {brew.volume} L | {brew.brew_date}")


if __name__ == "__main__":
    main()
