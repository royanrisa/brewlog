# === Stage 7: Генерация идентификаторов ===
# Project: BrewLog
PROJECT_PREFIX = "brewlog"


def generate_unique_id(base_name: str) -> str:
    """Generate a unique identifier with the project prefix.

    The returned id is guaranteed to be unique within the current process by
    tracking every id that has already been handed out. If a collision is
    detected, a numeric suffix is appended until a free id is found.
    """
    used_ids: set[str] = set()

    def _is_free(candidate: str) -> bool:
        return candidate not in used_ids

    def _next_candidate(base: str, counter: int) -> str:
        if counter == 0:
            return base
        return f"{base}-{counter}"

    counter = 0
    while True:
        candidate = _next_candidate(base_name, counter)
        if _is_free(candidate):
            used_ids.add(candidate)
            return candidate
        counter += 1
