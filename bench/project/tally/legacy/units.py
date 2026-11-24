"""Counts written with a unit, such as "3 dozen", turned into single pieces."""

UNITS = {"piece": 1, "pair": 2, "dozen": 12, "gross": 144}


def to_pieces(count, unit="piece"):
    """The number of single pieces in count units. A plural unit, such as "dozens", is read
    as its singular, in any letter case."""
    name = unit.lower()
    if name.endswith("s") and name[:-1] in UNITS:
        name = name[:-1]
    if name not in UNITS:
        raise ValueError(f"unknown unit: {unit}")
    return count * UNITS[name]


def parse_count(text):
    """A count such as "3 dozen" or "7", as a number of pieces."""
    parts = text.split()
    if len(parts) == 1:
        return int(parts[0])
    if len(parts) == 2:
        return to_pieces(int(parts[0]), parts[1])
    raise ValueError(f"not a count: {text!r}")
