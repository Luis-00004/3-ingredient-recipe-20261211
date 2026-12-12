#!/usr/bin/env python3
"""Write Luis's 3-ingredient recipe line to /output/entry.txt (or argv[1]).

Stdlib only, deterministic, creates the output parent directory itself.
"""
import os
import sys

LINE = (
    "Char half a 500g bag of frozen peas in a dry hot pan; smash the rest "
    "with 1 tbsp white miso and lemon into a coarse sauce, fold: sweet, "
    "smoky, umami-bright."
)


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    assert LINE and "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
