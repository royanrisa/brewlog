# === Stage 4: Редактирование записей ===
# Project: BrewLog
EDITABLE_BREW_FIELDS = ("name", "style", "volume", "date")


def can_edit_brew(brew, fields):
    if not isinstance(fields, (list, tuple, set)):
        return False
    allowed = set(EDITABLE_BREW_FIELDS)
    return isinstance(brew, dict) and all(f in allowed for f in fields)


def build_brew_update(brew, fields, values):
    if not can_edit_brew(brew, fields):
        raise ValueError("Only allowed fields may be edited")
    updated = dict(brew)
    for field in fields:
        if field in values:
            updated[field] = values[field]
    return updated


def validate_brew_update(brew, values):
    if not isinstance(brew, dict):
        raise TypeError("A brew must be a dict")
    if not isinstance(values, dict):
        raise TypeError("Values must be a dict")
    allowed = set(EDITABLE_BREW_FIELDS)
    for field in values:
        if field not in allowed:
            raise ValueError(f"Field {field!r} is not editable")
    if "name" in values and not isinstance(values["name"], str):
        raise ValueError("name must be a string")
    if "volume" in values and not isinstance(values["volume"], (int, float)):
        raise ValueError("volume must be a number")
    if "date" in values and not isinstance(values["date"], str):
        raise ValueError("date must be a string")
    return True


def apply_brew_update(brew, fields, values):
    validate_brew_update(brew, values)
    return build_brew_update(brew, fields, values)
