# === Stage 2: Проверка полей ===
# Project: BrewLog
"""Validation and input normalization for the 'brew' entity."""

from datetime import date


INVALID_NAME = "Название варки обязательно и не должно быть пустым."
INVALID_STYLE = "Стиль варки обязательно и не должен быть пустым."
INVALID_VOLUME = "Объём варки должен быть положительным числом (в литрах)."
INVALID_DATE = "Дата варки обязательна и должна быть в формате ГГГГ-ММ-ДД."


def normalize_text(value):
    """Return a trimmed, lowercased string or None if the input is empty."""
    if value is None:
        return None
    cleaned = str(value).strip().lower()
    return cleaned if cleaned else None


def normalize_volume(value):
    """Convert a volume input to a positive float, or None if invalid."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if number <= 0:
        return None
    return number


def normalize_date(value):
    """Parse a date string 'YYYY-MM-DD', returning a date or None."""
    if value is None:
        return None
    text = str(value).strip()
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def validate_brew(name, style, volume, brew_date):
    """Validate brew fields, returning a list of human-readable error messages.

    An empty list means the data is valid.
    """
    errors = []

    normalized_name = normalize_text(name)
    if not normalized_name:
        errors.append(INVALID_NAME)
    else:
        name = normalized_name

    normalized_style = normalize_text(style)
    if not normalized_style:
        errors.append(INVALID_STYLE)
    else:
        style = normalized_style

    normalized_volume = normalize_volume(volume)
    if normalized_volume is None:
        errors.append(INVALID_VOLUME)
    else:
        volume = normalized_volume

    normalized_date = normalize_date(brew_date)
    if normalized_date is None:
        errors.append(INVALID_DATE)
    else:
        brew_date = normalized_date

    return errors
