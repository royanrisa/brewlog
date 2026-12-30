# === Stage 3: Хранилище в памяти ===
# Project: BrewLog
"""In-memory store for brew sessions (stage 3 of BrewLog).

Provides add, get by id, and list operations backed by a simple
dictionary, with generated integer identifiers.
"""


class BrewSession:
    def __init__(self, name, style, volume_ml, date):
        self.id = None
        self.name = name
        self.style = style
        self.volume_ml = volume_ml
        self.date = date

    def __repr__(self):
        return (f"BrewSession(id={self.id!r}, name={self.name!r}, "
                f"style={self.style!r}, volume_ml={self.volume_ml}, "
                f"date={self.date!r})")


class BrewSessionStore:
    def __init__(self):
        self._sessions = {}
        self._next_id = 1

    def add(self, name, style, volume_ml, date):
        session = BrewSession(name, style, volume_ml, date)
        session.id = self._next_id
        self._next_id += 1
        self._sessions[session.id] = session
        return session

    def get(self, session_id):
        return self._sessions.get(session_id)

    def list(self):
        return list(self._sessions.values())


if __name__ == "__main__":
    store = BrewSessionStore()
    first = store.add("Stout", "Stout", 5000, "2024-01-15")
    second = store.add("Lager", "Lager", 10000, "2024-02-01")
    print(first)
    print(second)
    print(store.get(1))
    print(store.list())
