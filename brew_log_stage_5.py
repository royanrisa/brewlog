# === Stage 5: Удаление и восстановление ===
# Project: BrewLog
from datetime import date

class Brew:
    def __init__(self, name, style, volume, date, soft_deleted=False):
        self.id = None
        self.name = name
        self.style = style
        self.volume = volume
        self.date = date
        self.soft_deleted = soft_deleted

    def delete(self):
        self.soft_deleted = True

    def restore(self):
        self.soft_deleted = False

    def __repr__(self):
        if self.soft_deleted:
            return f"<Brew {self.name} (deleted)>"
        return f"<Brew {self.name}>"


class BrewLogStore:
    def __init__(self):
        self._brews = []
        self._counter = 0

    def add(self, name, style, volume, date):
        brew = Brew(name, style, volume, date)
        self._counter += 1
        brew.id = self._counter
        self._brews.append(brew)
        return brew

    def soft_delete(self, brew_id):
        for brew in self._brews:
            if brew.id == brew_id and not brew.soft_deleted:
                brew.delete()
                return True
        return False

    def restore(self, brew_id):
        for brew in self._brews:
            if brew.id == brew_id and brew.soft_deleted:
                brew.restore()
                return True
        return False

    def get(self, brew_id):
        for brew in self._brews:
            if brew.id == brew_id:
                return brew
        return None

    def list_active(self):
        return [b for b in self._brews if not b.soft_deleted]

    def list_all(self):
        return list(self._brews)


def demo():
    store = BrewLogStore()
    a = store.add("IPA", "India Pale Ale", 20.0, date(2024, 5, 1))
    b = store.add("Stout", "Stout", 23.0, date(2024, 6, 1))

    print(store.list_active())
    store.soft_delete(b.id)
    print(store.list_active())
    store.restore(b.id)
    print(store.list_active())
    print(store.get(a.id).soft_deleted)


if __name__ == "__main__":
    demo()
