"""Items and their counts, kept in a JSON data file."""

import json
from pathlib import Path


class StoreError(Exception):
    """A problem with the data file or with a request. The message is shown to the user."""


class Store:
    """The items of one data file, by name. Each item has a count and a list of tags."""

    def __init__(self, path):
        self.path = Path(path)
        self.items = {}

    @classmethod
    def load(cls, path):
        """Reads the data file at path. A missing file is an empty store."""
        store = cls(path)
        if not store.path.exists():
            return store
        try:
            data = json.loads(store.path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise StoreError(f"cannot read {path}: {error}") from None
        if not isinstance(data, dict) or not isinstance(data.get("items"), list):
            raise StoreError(f"{path} is not a tally data file")
        for entry in data["items"]:
            if not valid_entry(entry):
                raise StoreError(f"{path} holds an item that is not valid: {entry!r}")
            store.items[entry["name"]] = {"qty": entry["qty"], "tags": sorted(set(entry["tags"]))}
        return store

    def save(self):
        """Writes every item to the data file, sorted by name."""
        data = {"items": [{"name": name, "qty": item["qty"], "tags": item["tags"]}
                          for name, item in self.sorted_items()]}
        self.path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

    def add(self, name, qty, tags=()):
        """Adds qty to the item called name, creating it if needed. Returns the new count."""
        if qty < 1:
            raise StoreError("quantity must be a positive whole number")
        item = self.items.setdefault(name, {"qty": 0, "tags": []})
        item["qty"] += qty
        item["tags"] = sorted(set(item["tags"]) | set(tags))
        return item["qty"]

    def remove(self, name):
        """Removes the item called name."""
        if name not in self.items:
            raise StoreError(f"no item named {name}")
        del self.items[name]

    def sorted_items(self):
        """The (name, item) pairs, sorted by name."""
        return sorted(self.items.items())


def valid_entry(entry):
    """True when entry has a string name, a whole-number qty and a list of string tags."""
    return (isinstance(entry, dict) and isinstance(entry.get("name"), str)
            and type(entry.get("qty")) is int and isinstance(entry.get("tags"), list)
            and all(isinstance(tag, str) for tag in entry["tags"]))
