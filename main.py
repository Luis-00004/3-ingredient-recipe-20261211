#!/usr/bin/env python3
"""Write Luis's 3-ingredient recipe line to /output/entry.txt (or argv[1]).

Stdlib only, deterministic, creates the output parent directory itself.
"""
import os
import sys

MAX_CHARS = 160
INGREDIENTS = ("frozen peas", "white miso", "lemon")
LINE = (
    "Char half a 500g bag of frozen peas in a dry hot pan; smash the rest "
    "with 1 tbsp white miso and lemon into a coarse sauce, fold: sweet, "
    "smoky, umami-bright."
)


def validate_line(line):
    """Guard the kit contract: one line, within the char limit, and
    naming exactly the three declared ingredients (no more, no less)."""
    assert line and "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    lowered = line.lower()
    for ingredient in INGREDIENTS:
        assert lowered.count(ingredient) == 1, ingredient
    return line.encode("utf-8")


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    data = validate_line(LINE)
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
